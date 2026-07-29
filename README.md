# 🪑 Smart Ergonomics & Posture Monitor

A real-time desktop application that monitors a user's sitting posture using Machine Learning and OpenCV. The application detects incorrect posture through a webcam, alerts the user with sound and desktop notifications, and generates session reports for posture analysis.

---

## 📌 Features

- 📷 Real-time posture monitoring using webcam
- 🤖 Machine Learning-based posture classification
- 👤 Face detection using OpenCV Haar Cascade
- ⏸️ Automatically pauses posture prediction when no face is detected
- ▶️ Automatically resumes monitoring when the user returns
- 🔔 Desktop notifications for prolonged bad posture
- 🔊 Audio alerts after continuous bad posture
- ⏱️ Configurable alert timer and cooldown
- 📊 Session statistics tracking
- 📈 Automatic report generation with graphs
- 💾 Session history stored in CSV
- 🖥️ Desktop application (Python)

---

## 🛠️ Tech Stack

- Python
- OpenCV
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Plyer
- Playsound3

---

## 📂 Project Structure

```text
SMART ERGONOMICS & POSTURE MONITOR/

│
├── app.py                     # Application entry point
├── predict.py                 # Real-time posture detection
├── train.py                   # Model training
├── utils.py                   # Image preprocessing
├── session_stats.py           # Session statistics
├── report_generator.py        # Report generation
├── config.py                 # Configuration and paths
│
├── models/
│   └── posture_model_ver_1.pkl
│
├── sounds/
│   ├── faah.mp3 
│
├── logs/
│   ├── session_log.csv
|   ├── HISTORYREPORT.png
│   └── reports/
│
├── dataset/
│
├── requirements.txt
└── README.md
```

---

# Dataset

The custom dataset contains **1,085 manually captured images** across **7 posture classes**.

All images were captured using a webcam under controlled conditions and manually labeled.

### Classes

| Label | Class |
|------:|----------------|
| 1 | Good |
| 2 | Head Down |
| 3 | Lean Left |
| 4 | Lean Right |
| 5 | Slouch |
| 6 | Too Close |
| 7 | Too Far |

---

# Image Preprocessing

Each image undergoes the following preprocessing pipeline:

```
Image
    ↓
Resize (100×100)
    ↓
Grayscale Conversion
    ↓
Normalization
    ↓
Flatten
    ↓
Prediction
```

---

# 🧠 Working Pipeline

```text
Start Application
        │
        ▼
Initialize Webcam
        │
        ▼
Detect Face (Haar Cascade)
        │
   ┌────┴────┐
   │         │
No Face    Face Detected
   │         │
Pause      Preprocess Image
Prediction      │
   │            ▼
Display      Predict Posture
"No Person"     │
   │            ▼
Resume       Good / Bad Posture
When Face        │
Returns          ▼
            Alert System
                 │
                 ▼
        Session Statistics
                 │
                 ▼
        Generate Reports
```

# Machine Learning Models Evaluated

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)

### Best Performing Model

| Model | Accuracy |
|--------|---------:|
| Logistic Regression | **99.08%** |

---

# Alert System

The application continuously monitors posture.

If an incorrect posture is maintained for **5 seconds**, the application:

- Plays an alert sound
- Shows a desktop notification
- Logs the alert

A cooldown mechanism prevents repeated notifications.

---

# 👤 Face Detection

The application uses OpenCV's **Haar Cascade Face Detector** to determine whether a user is present in front of the webcam before performing posture classification.

### Behaviour

- Face detected → Posture prediction starts.
- No face detected → Prediction pauses automatically.
- User returns → Prediction resumes within the same session.
- Prevents false posture predictions when the chair is empty.
- Prevents unnecessary posture alerts.

---

# Session Statistics

During each monitoring session, the application records:

- Total Session Time
- Good Posture Time
- Bad Posture Time
- Good Posture Percentage
- Bad Posture Percentage
- Total Alerts Generated

---

# Report Generation

After each session, the application automatically generates:

- Session Log (CSV)
- Good vs Bad Posture Pie Chart
- Good vs Bad Time Bar Chart
- Historical Dashboard

Reports are stored inside:

```text
logs/
└── reports/
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project directory

```bash
cd SMART-ERGONOMICS-POSTURE-MONITOR
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run the Application

```bash
python app.py
```

---

# Requirements

- Python 3.13 (Recommended)
- Webcam
- Windows Operating System

---

# Future Improvements

- Improve dataset diversity and increase dataset size.
- Improve posture classification accuracy.
- Replace pixel-based classification with body landmark detection.
- User profiles and personalized posture reports.
- PDF report generation.
- Cloud data synchronization.
- Cross-platform desktop support.
- Modern desktop GUI.

---

# Screenshots

Add screenshots here after deployment.

Example:

```
screenshots/

home.png

alert.png

report.png
```

---

# Author

**Rishabh Anil Sharma**

B.Tech Computer Science Engineering

Python | Machine Learning | Data Science

---

# License

This project is intended for educational and portfolio purposes.