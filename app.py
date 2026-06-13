from flask import Flask, render_template, Response, jsonify
import cv2, numpy as np, threading, time, os
from math import hypot
from datetime import datetime
from collections import deque
import mediapipe as mp

app = Flask(__name__)

# ── MEDIAPIPE ──
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ── KEYBOARD ──
KEYS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + list("0123456789") + [
    ".", ",", "!", "?", "SPC", "DEL", "SAVE"
]

# ── SETTINGS ──
BLINK_THRESHOLD = 3.8
BLINK_FRAMES    = 2
LONG_BLINK_FRAMES = 6   # ⭐ NEW
FRAMES_ACTIVE   = 15
BLINK_COOLDOWN  = 0.8

# ── STATE ──
state = {
    "text": "",
    "letter_index": 0,
    "frames": 0,
    "blinking_frames": 0,
    "blink_value": 0.0,
    "face_detected": False,
    "keys_typed": 0,
    "total_blinks": 0,
    "last_key": "",
    "last_blink_time": 0,
    "paused": False,   # ⭐ NEW
}

lock = threading.Lock()
frame_buf = [None]
frame_lock = threading.Lock()

# ── HELPERS ──
def get_eye_landmarks(landmarks, indices, w, h):
    return [(int(landmarks[i].x * w), int(landmarks[i].y * h)) for i in indices]

def blink_ratio(eye):
    left = eye[0]
    right = eye[3]
    top = ((eye[1][0]+eye[2][0])//2, (eye[1][1]+eye[2][1])//2)
    bottom = ((eye[5][0]+eye[4][0])//2, (eye[5][1]+eye[4][1])//2)

    hor = hypot(left[0]-right[0], left[1]-right[1])
    ver = hypot(top[0]-bottom[0], top[1]-bottom[1])

    return hor / (ver + 1e-6)

# ── PROCESS THREAD ──
def processing_thread():
    cap = cv2.VideoCapture(0)

    smooth_blink = deque(maxlen=5)

    while True:
        ok, frame = cap.read()
        if not ok:
            continue

        frame = cv2.flip(frame, 1)
        h, w = frame.shape[:2]
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = face_mesh.process(rgb)

        with lock:
            state["frames"] += 1
            state["face_detected"] = results.multi_face_landmarks is not None

            if not results.multi_face_landmarks:
                continue

            mesh = results.multi_face_landmarks[0].landmark

            left_eye_idx  = [33,160,158,133,153,144]
            right_eye_idx = [362,385,387,263,373,380]

            left_eye  = get_eye_landmarks(mesh, left_eye_idx, w, h)
            right_eye = get_eye_landmarks(mesh, right_eye_idx, w, h)

            # ── BLINK DETECTION ──
            lr = blink_ratio(left_eye)
            rr = blink_ratio(right_eye)
            blink = (lr + rr) / 2

            smooth_blink.append(blink)
            blink = sum(smooth_blink) / len(smooth_blink)

            state["blink_value"] = round(blink, 2)

            now = time.time()

            if blink > BLINK_THRESHOLD:
                state["blinking_frames"] += 1

                cooldown_ok = (now - state["last_blink_time"]) >= BLINK_COOLDOWN

                # ⭐ LONG BLINK → TOGGLE PAUSE
                if state["blinking_frames"] >= LONG_BLINK_FRAMES:
                    state["paused"] = not state["paused"]
                    state["blinking_frames"] = 0
                    state["last_key"] = "PAUSED" if state["paused"] else "RESUMED"
                    time.sleep(0.5)  # prevent repeat toggle

                # ⭐ SHORT BLINK → TYPE (only if not paused)
                elif (state["blinking_frames"] >= BLINK_FRAMES 
                      and cooldown_ok 
                      and not state["paused"]):

                    k = KEYS[state["letter_index"]]

                    if k == "SPC":
                        state["text"] += " "
                    elif k == "DEL":
                        state["text"] = state["text"][:-1]
                    elif k == "SAVE":
                        os.makedirs("output", exist_ok=True)
                        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                        with open(f"output/BlinkType_{ts}.txt", "w") as f:
                            f.write(state["text"])
                        state["last_key"] = "SAVED"
                    else:
                        state["text"] += k

                    state["keys_typed"] += 1
                    state["total_blinks"] += 1
                    state["last_blink_time"] = now
                    state["blinking_frames"] = 0

            else:
                state["blinking_frames"] = 0

            # ── AUTO SCAN (STOP WHEN PAUSED) ──
            if not state["paused"]:
                if state["frames"] >= FRAMES_ACTIVE:
                    state["letter_index"] = (state["letter_index"] + 1) % len(KEYS)
                    state["frames"] = 0

        with frame_lock:
            frame_buf[0] = frame.copy()

# ── VIDEO ──
def generate_frames():
    while True:
        with frame_lock:
            f = frame_buf[0]

        if f is None:
            continue

        _, buf = cv2.imencode('.jpg', f)
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + buf.tobytes() + b'\r\n')

# ── ROUTES ──
@app.route('/')
def index():
    return render_template('index.html', keys=KEYS)

@app.route('/video')
def video():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/state')
def get_state():
    with lock:
        return jsonify(state)

# ── MAIN ──
if __name__ == '__main__':
    os.makedirs("output", exist_ok=True)
    threading.Thread(target=processing_thread, daemon=True).start()
    app.run(host='0.0.0.0', port=5000, threaded=True)