import pickle
from config import HAARCASCADE_PATH, MODEL_PATH
import cv2
from utils import PreProcessImg
import time
from playsound3 import playsound
from config import SOUND_PATH
from plyer import notification
from session_stats import SessionStats

stats = SessionStats()



face_detector = cv2.CascadeClassifier(str(HAARCASCADE_PATH))

def face_present(frame):
    gray_face = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray_face, scaleFactor=1.1, minNeighbors=5)
    return len(faces) > 0

def showNotification():
    try:
        notify = getattr(notification, "notify", None)
        if callable(notify):
            notify(
                title = "Smart Ergonomics Monitor",
                message = "Bad Posture detected\nPlease straighten up your back",
                timeout = 5,
            )
    except Exception as e:
        print(f"Notification error: {e}")

def playALert():
    playsound(str(SOUND_PATH), block = False )

LABELS = {
    1: "Good",
    2: "Head Down",
    3: "Lean Left",
    4: "Lean Right",
    5: "Slouch",
    6: "Too Close",
    7: "Too Far",
}

BAD_POSTURES = {
    "Head Down",
    "Lean Left",
    "Lean Right",
    "Slouch",
    "Too Close",
    "Too Far",
}


def load_model():
    with open(MODEL_PATH, "rb") as file:
        return pickle.load(file)
    

        
    


print("Model loaded successfully.")


def predict_posture(model, frame):
    preprocessed_frame = PreProcessImg(frame)
    preprocessed_frame = preprocessed_frame.reshape(1, -1)
    prediction = model.predict(preprocessed_frame)
    return int(prediction[0])

def main():
    model = load_model()
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Unable to access webcam.")
        exit()


    bad_posture_start_time = None
    ALERT_TIME = 5  # seconds
    ALERT_COOLDOWN = 10
    bad_posture_start = None
    last_alert_time = 0

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame.")
                break
            
            if face_present(frame):
                cv2.putText(
                    frame,
                    "Face Detected",
                    (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2,
                )
                prediction = predict_posture(model, frame)
                
    
            
            else:
                cv2.putText(
                    frame,
                    "No Face Detected",
                    (20, 120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    2,
                )
                prediction = None
                bad_posture_start_time = None
                elapsed_time = 0
                
            if prediction is not None:
                posture = LABELS.get(prediction, "Unknown")
            else:
                posture = "Unknown"
            stats.update(posture)
            current_time = time.time()
            if posture in BAD_POSTURES:
                if bad_posture_start_time is None:
                    bad_posture_start_time = current_time
                elapsed_time = current_time - bad_posture_start_time
                if elapsed_time > ALERT_TIME:
                    if time.time() - last_alert_time > ALERT_COOLDOWN:
                        print("⚠ Bad posture detected!")
                        playALert()
                        showNotification()
                        stats.addAlert()
                        last_alert_time = time.time()

            else:
                bad_posture_start_time = None
                elapsed_time = 0
            cv2.putText(
                frame,
                f"Posture: {posture}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )
            cv2.putText(
                frame,
                (
                    f"BAD POSTURE ALERT: {elapsed_time:.2f} seconds"
                    if elapsed_time > 0
                    else "Good Posture"
                ),
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 0, 0),
                2,
            )
            cv2.imshow("Smart Ergonomics Monitor", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        stats.summary()
        cap.release()
        cv2.destroyAllWindows()
