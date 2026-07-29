import os
import cv2
import pickle
import pandas as pd

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score
)

from config import DATASET_PATH, MODEL_PATH, REPORT_PATH
from utils import PreProcessImg


CLASS_NAME = {
    "good": 1,
    "head_down": 2,
    "lean_left": 3,
    "lean_right": 4,
    "slouch": 5,
    "too_close": 6,
    "too_far": 7,
}

LABELS = {v: k for k, v in CLASS_NAME.items()}


# -----------------------------
# Load Model
# -----------------------------
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


# -----------------------------
# Evaluation
# -----------------------------
results = []

y_true = []
y_pred = []

for class_name, actual_label in CLASS_NAME.items():

    folder_path = os.path.join(DATASET_PATH, class_name)

    for file_name in os.listdir(folder_path):

        if not file_name.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        image_path = os.path.join(folder_path, file_name)

        image = cv2.imread(image_path)

        if image is None:
            continue

        processed_image = PreProcessImg(image)
        processed_image = processed_image.reshape(1, -1)

        prediction = model.predict(processed_image)[0]

        y_true.append(actual_label)
        y_pred.append(prediction)

        results.append({
            "Filename": file_name,
            "Actual Label": class_name,
            "Predicted Label": LABELS[prediction],
            "Correct": prediction == actual_label
        })


# -----------------------------
# Save Prediction Results
# -----------------------------
results_df = pd.DataFrame(results)

results_df.to_csv(
    REPORT_PATH / "evaluation_results.csv",
    index=False
)


# -----------------------------
# Save Classification Report
# -----------------------------
report = classification_report(
    y_true,
    y_pred,
    target_names=CLASS_NAME.keys(),
    output_dict=True
)

report_df = pd.DataFrame(report).transpose()

report_df.to_csv(
    REPORT_PATH / "classification_report.csv"
)


# -----------------------------
# Save Confusion Matrix
# -----------------------------
cm = confusion_matrix(y_true, y_pred)

cm_df = pd.DataFrame(
    cm,
    index=CLASS_NAME.keys(),
    columns=CLASS_NAME.keys()
)

cm_df.to_csv(
    REPORT_PATH / "confusion_matrix.csv"
)


# -----------------------------
# Console Summary
# -----------------------------
accuracy = accuracy_score(y_true, y_pred)

print("=" * 60)
print("Evaluation Completed Successfully")
print("=" * 60)

print(f"Total Images : {len(results_df)}")
print(f"Accuracy     : {accuracy * 100:.2f}%")

print("\nFiles Generated:")
print("1. evaluation_results.csv")
print("2. classification_report.csv")
print("3. confusion_matrix.csv")