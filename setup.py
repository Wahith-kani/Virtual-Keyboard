#!/usr/bin/env python3
import os, sys, subprocess, urllib.request, bz2, shutil

MODEL_URL  = "http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2"
MODEL_DIR  = "shape.dat"
MODEL_FILE = "shape_predictor_68_face_landmarks.dat"

def pr(icon, msg): print(f"{icon}  {msg}")

def check_python():
    v = sys.version_info
    if v.major < 3 or (v.major == 3 and v.minor < 8):
        pr("❌", f"Python 3.8+ required."); sys.exit(1)
    pr("✅", f"Python {v.major}.{v.minor}.{v.micro}")

def install_deps():
    pr("📦", "Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"])
        pr("✅", "Dependencies installed!")
    except: pr("⚠️", "Some packages failed. Continuing...")

def download_model():
    os.makedirs(MODEL_DIR, exist_ok=True)
    out = os.path.join(MODEL_DIR, MODEL_FILE)
    bz2_path = out + ".bz2"
    if os.path.exists(out):
        pr("✅", "Model already exists!"); return
    pr("📥", "Downloading face landmark model (~60MB)...")
    try:
        def progress(count, block, total):
            pct = int(count * block * 100 / total)
            print(f"\r    Progress: {min(pct,100)}%", end='', flush=True)
        urllib.request.urlretrieve(MODEL_URL, bz2_path, progress)
        print()
        pr("📦", "Extracting...")
        with bz2.open(bz2_path, 'rb') as fi, open(out, 'wb') as fo:
            shutil.copyfileobj(fi, fo)
        os.remove(bz2_path)
        pr("✅", "Model ready!")
    except Exception as e:
        pr("❌", f"Download failed: {e}")
        pr("ℹ️",  f"Manual: {MODEL_URL}")

def check_camera():
    pr("📷", "Checking camera...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ok, _ = cap.read(); cap.release()
            if ok: pr("✅", "Camera OK!"); return
        pr("⚠️", "Camera not found.")
    except Exception as e:
        pr("⚠️", f"Camera check failed: {e}")

def main():
    print("\n" + "="*50)
    print("  BlinkType Assist v3.0 — Setup")
    print("="*50 + "\n")
    check_python()
    for d in ["output","static/css","static/js","templates","shape.dat"]:
        os.makedirs(d, exist_ok=True)
    pr("✅", "Directories ready!")
    install_deps()
    download_model()
    check_camera()
    print("\n" + "="*50)
    print("  Setup Complete! Run: python app.py")
    print("  Then open: http://127.0.0.1:5000/")
    print("="*50)

if __name__ == "__main__":
    main()