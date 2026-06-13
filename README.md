# BlinkType Assist 🚀

**Eye-Controlled Typing System** — A revolutionary assistive technology web application that enables users to type using only eye blinks.

![Version](https://img.shields.io/badge/version-3.0-brightgreen)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Flask](https://img.shields.io/badge/flask-2.3+-orange)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Features

| Feature | Description | Status |
|---------|-------------|--------|
| 📷 **Live Camera Feed** | Real-time video with face detection | ✅ |
| ⌨️ **Virtual Keyboard** | A-Z, 0-9, Space, Delete, Symbols | ✅ |
| 👁 **Blink Detection** | Advanced eye-tracking with dlib | ✅ |
| 🎯 **Active Key Highlight** | Visual glow effect on current key | ✅ |
| 📝 **Text Board** | Real-time typed text display | ✅ |
| 💾 **Save Options** | Download as TXT or PDF | ✅ |
| 🔊 **Sound Effects** | Audio feedback on key selection | ✅ |
| 🔊 **Text-to-Speech** | Speak typed text aloud | ✅ |
| ⚙️ **Calibration** | Adjustable sensitivity settings | ✅ |
| 📊 **Statistics** | Session tracking & analytics | ✅ |
| ⌨️ **Keyboard Shortcuts** | Quick actions with hotkeys | ✅ |
| 📱 **Responsive Design** | Works on all screen sizes | ✅ |

---

## 📁 Project Structure

```
BlinkType-Assist/
├── app.py                          # Flask backend + blink detection
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── templates/
│   └── index.html                  # Main UI template
├── static/
│   ├── css/
│   │   └── style.css              # Modern responsive styles
│   └── js/
│       └── app.js                 # Interactive frontend logic
├── shape.dat/                     # dlib model folder
│   └── shape_predictor_68_face_landmarks.dat  # Face landmark model
└── output/                        # Saved text files
    └── typed_text.txt
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Webcam/Camera
- Good lighting conditions

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Download Face Landmark Model

Download the dlib face landmark model:

```bash
# Option 1: Direct download
wget http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2

# Extract
bunzip2 shape_predictor_68_face_landmarks.dat.bz2

# Move to shape.dat folder
mv shape_predictor_68_face_landmarks.dat shape.dat/
```

Or manually:
1. Download from: http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
2. Extract the `.bz2` file
3. Place `shape_predictor_68_face_landmarks.dat` in the `shape.dat/` folder

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open in Browser

Navigate to: **http://127.0.0.1:5000/**

⚠️ **Important:** Always access via `http://127.0.0.1:5000/` — never open `index.html` directly!

---

## 📖 How to Use

### 1. Position Yourself
- Sit **40-70cm** from the camera
- Ensure **good front lighting**
- Keep your face centered in the frame

### 2. Watch the Keyboard
- The keyboard automatically scans through:
  - **A-Z** (letters)
  - **0-9** (numbers)
  - **SPC** (space)
  - **DEL** (delete)
  - **.,!?** (symbols)

### 3. Blink to Type
- When the desired key is **highlighted (glowing green)**, **blink firmly**
- The key will be added to the text board

### 4. Special Keys
| Key | Action |
|-----|--------|
| **SPC** | Add a space |
| **DEL** | Delete last character |
| **.** | Period |
| **,** | Comma |
| **!** | Exclamation |
| **?** | Question mark |

---

## ⚙️ Calibration Settings

Click the **⚙️ Settings** button (bottom-right) to adjust:

| Setting | Default | Range | Description |
|---------|---------|-------|-------------|
| **Blink Threshold** | 3.5 | 2.0 – 7.0 | Lower = more sensitive |
| **Confirm Frames** | 2 | 1 – 8 | Frames to confirm blink |
| **Scan Speed** | 20 | 8 – 50 | Higher = more time per key |
| **Sound Effects** | On | On/Off | Audio feedback toggle |

### Tips:
- **Blinks not detected?** Lower the threshold
- **Too many false positives?** Raise the threshold
- **Keyboard too fast?** Increase scan speed
- **Keyboard too slow?** Decrease scan speed

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + S` | Save as TXT |
| `Ctrl + P` | Save as PDF |
| `Ctrl + Z` | Undo last character |
| `Ctrl + Delete` | Clear all text |
| `Esc` | Close modals |
| `?` | Show help |

---

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main page |
| `/video` | GET | MJPEG camera stream |
| `/state` | GET | Current app state (JSON) |
| `/clear` | POST | Clear typed text |
| `/save` | POST | Save text to file |
| `/undo` | POST | Undo last character |
| `/settings` | POST | Update calibration |
| `/stats` | GET | Session statistics |
| `/speak` | GET | Get text for TTS |
| `/health` | GET | Health check |

---

## 🎨 Customization

### Change Colors
Edit CSS variables in `static/css/style.css`:

```css
:root {
    --accent-primary: #00ffb3;    /* Main accent color */
    --accent-secondary: #00cc8f;  /* Secondary accent */
    --bg-primary: #05070a;        /* Background */
    /* ... more variables */
}
```

### Add More Keys
Edit the `KEYS` array in `app.py`:

```python
KEYS = (
    list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + 
    list("0123456789") + 
    ["SPC", "DEL", ".", ",", "!", "?", "@", "#"]  # Add more
)
```

---

## 🐛 Troubleshooting

### Camera Not Working
```bash
# Check camera permissions
# On Linux: sudo apt-get install v4l-utils
# On macOS: Check System Preferences > Security & Privacy
# On Windows: Check Privacy settings
```

### dlib Installation Issues
```bash
# Install build dependencies first
# Ubuntu/Debian:
sudo apt-get install build-essential cmake

# macOS:
brew install cmake

# Then reinstall:
pip install dlib --force-reinstall
```

### Model Not Found
```bash
# Download and place in correct location
wget http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
bunzip2 shape_predictor_68_face_landmarks.dat.bz2
mkdir -p shape.dat
mv shape_predictor_68_face_landmarks.dat shape.dat/
```

### Slow Performance
- Reduce camera resolution in `app.py`
- Increase `FRAMES_ACTIVE` value
- Close other applications

---

## 📊 Performance Tips

1. **Use good lighting** — Face detection works best with even, front lighting
2. **Keep head steady** — Minimize head movement while typing
3. **Practice blinking** — Firm, deliberate blinks work best
4. **Adjust settings** — Calibrate for your specific environment

---

## 🛡️ Privacy

- All processing is done **locally** on your machine
- No data is sent to external servers
- Camera feed is only used for blink detection
- Text is saved only when you choose to download

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 📄 License

MIT License — feel free to use, modify, and distribute!

---

## 🙏 Acknowledgments

- [dlib](http://dlib.net/) — Face detection and landmarks
- [OpenCV](https://opencv.org/) — Computer vision
- [Flask](https://flask.palletsprojects.com/) — Web framework

---

## 📞 Support

Having issues? Check:
1. [Troubleshooting section](#-troubleshooting)
2. Browser console for errors
3. Flask server logs

---

**Made with ❤️ for accessibility**

*Empowering communication through technology*
