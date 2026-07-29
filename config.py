from pathlib import Path

MODEL_DIR = Path("models")
MODEL_PATH = MODEL_DIR / "posture_model_ver_1.pkl"
DATASET_PATH = "datasets\\raw"
RANDOM_STATE = 42
IMAGE_SIZE= (100, 100)
SOUND_PATH = Path("sounds") / "FAAHHH.mp3"
LOG_DIR = Path("logs")
LOG_PATH = LOG_DIR / "posture.log"
CSV_FILE = LOG_DIR / "session_log.csv"
REPORT_PATH = LOG_DIR / "reports"
HAARCASCADE_PATH = Path(
    "haarcascade/haarcascade_frontalface_default.xml"
)