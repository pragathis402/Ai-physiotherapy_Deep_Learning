# AI-Based Physiotherapy Using Deep Learning

> A home-based clinical rehabilitation assistant featuring real-time webcam pose tracking, multi-category exercise library (50 exercises with video demonstrations), correct vs. incorrect movement recognition, and LLM clinical guidance.

---

## 🌟 Reconstructed Project Flow

```
[Login / Register]
       │
       ▼
[Email Verification with 6-Digit OTP]
       │
       ▼
[Rehabilitation Dashboard]
       ├── Live Patient Webcam with MediaPipe Skeletal Overlay (33 Landmarks)
       ├── Synchronized Clinical Exercise Video Demonstration (YouTube Embed)
       ├── Exercise Library (5 Categories × 10 Exercises = 50 Total Movements)
       ├── Biomechanical Kinematic Angle Meters (Knees, Hips, Spine)
       ├── Correct vs Incorrect Movement Recognition (UI-PRMD Reference)
       ├── Dual-Branch AI Scoring (CNN+LSTM, GMM, Fused Quality, KIMORE 0–50)
       ├── LLM Biomechanical Guidance & Adaptive Exercise Suggestions
       └── Audio Voice Coaching & Repetition Counter
```

---

## 📂 Project Structure

```
e:\deeplearning\ai_physiotherapy\
├── backend/
│   ├── app.py                      # Flask server with auth, OTP, library, pose evaluator
│   ├── models/
│   │   ├── database.py             # User (auth/OTP), ExerciseSession, RepetitionLog models
│   │   ├── ml_engine.py            # Dual-branch ML pipeline (CNN+LSTM surrogate, GMM, UI-PRMD)
│   │   └── pose_analyzer.py        # 33-point MediaPipe pose evaluator & LLM clinical reasoning
│   ├── utils/
│   │   ├── auth.py                 # Password hashing (salt+sha256), OTP generator, email simulator
│   │   └── exercise_library.py     # 50 exercises across 5 categories with YouTube embeds
│   └── data/                       # Extracted UI-PRMD dataset CSVs
├── frontend/
│   ├── templates/
│   │   ├── login.html              # Login & registration portal with OTP redirection
│   │   ├── verify_email.html       # 6-digit OTP verification interface with countdown & resend
│   │   └── dashboard.html          # Dual-view webcam + video player + real-time skeletal overlay
│   └── static/
│       ├── css/
│       │   ├── main.css            # Base stylesheet & variables
│       │   └── dashboard.css       # Dark glassmorphic workspace & recognition HUD
│       └── js/
│           └── dashboard.js        # MediaPipe pose pipeline, skeletal canvas, speech coach
├── database/
│   └── physiotherapy.db            # SQLite database for persistent patient session records
├── requirements.txt
├── start.bat
└── README.md
```

---

## 🏋️ Exercise Catalog (5 Categories × 10 Exercises = 50 Total)

1. **Rehabilitation & Mobility** (10 exercises): Deep Squat, Hurdle Step, Inline Lunge, Side Lunge, Sit to Stand, Forward Trunk Bend, Shoulder External Rotation, Elbow Flexion & Extension, Cervical Neck Rotation, Standing Hip Hinge.
2. **Lower Body Strength** (10 exercises): Sumo Squat, Glute Bridge, Calf Raises, Step Ups, Wall Sit Hold, Reverse Lunge, Jump Squat, Single Leg Deadlift, Lateral Band Walk, Standing Hip Circles.
3. **Upper Body Rehabilitation** (10 exercises): Standard Push Up, Wall Push Up, Pike Push Up, Chair Tricep Dips, Lateral Arm Raises, Front Arm Raises, Standing Arm Circles, Prone Superman, Plank Shoulder Taps, Bent-Over Reverse Fly.
4. **Core & Spine Stability** (10 exercises): Forearm Plank, Side Plank Hold, Dead Bug Protocol, Bird Dog Movement, Mountain Climber, Supine Leg Raises, Seated Russian Twist, Flutter Kicks, Hollow Body Hold, Superman Isometric Hold.
5. **Flexibility & Recovery** (10 exercises): Standing Hamstring Stretch, Half-Kneeling Hip Flexor Stretch, Standing Quad Stretch, Cross-Body Shoulder Stretch, Supine Spinal Twist, Quadruped Cat Cow, Child's Pose Decompression, Standing Chest Opener, Ankle Mobility Circles, Gentle Half Neck Rolls.

---

## 🚀 How to Run

1. **Start the application**:
   ```powershell
   cd e:\deeplearning\ai_physiotherapy\backend
   python app.py
   ```
   *Or double-click `start.bat`.*

2. **Access in browser**:
   Open **`http://localhost:5000`**

3. **Login credentials**:
   - **Quick Demo Account**: `patient@rehab.com` / `password123` (Pre-verified)
   - Or register a new account and verify with the generated 6-digit OTP.

4. **In the Dashboard**:
   - Click **"Enable Real-Time Camera"** to turn on your webcam with skeletal tracking.
   - Choose any exercise from the 5 categories (e.g., *Deep Squat*, *Inline Lunge*, *Sit to Stand*).
   - The reference video plays on the right; follow the tempo while your webcam analyzes your movement on the left.
   - If performing incorrectly or with compensatory posture, the LLM diagnostic engine alerts you and suggests an alternative exercise.
   - You can also test without a webcam using the **"Evaluate Test Movement (Demo)"** button.


---

## 🆕 v2 — vision-demos feature port

| vision-demos project | Feature in this app | Where |
|---|---|---|
| chin_ups | True per-rep descent / ascent timing from timestamps (replaces fixed 42/58 split) | Video Lab, ROM Grade |
| pull_ups | Personal calibration + **FULL / PARTIAL** range-of-motion grading with adjustable tolerance | ROM Grade tab |
| running | Cadence (steps/min), foot-strike detection, L/R step symmetry, knee flexion at contact | Gait tab |
| deadlift | Per-rep back verdict (Straight / Slightly Rounded / Rounded) with probability | rep table + chart |
| dance_sync | DTW similarity of each rep to your calibrated reference rep, bilateral sync timeline | rep table |
| all demos (`main.py` on a clip) | **Video Lab**: upload a recorded set, MediaPipe runs offline, full report | Video Lab tab |
| rock_climbing / 3D | Not applicable to rehabilitation (hold segmentation / LiDAR) — intentionally skipped | — |

Extras: live 45 s capture buffer, "Analyze last set" button, quality score per rep, clinical notes, JSON report download.

New endpoints: `POST /api/analytics/session-analyze`, `POST /api/analytics/video-analyze`,
`GET|DELETE /api/analytics/calibration/<exercise_id>`, `POST /api/analytics/calibration`.
Engine: `backend/models/vision_analytics.py`. Calibrations are stored in `database/calibrations.json`.
Video Lab requires `mediapipe==0.10.14` (pinned in requirements.txt).
