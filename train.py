import numpy as np
import cv2
import pandas as pd 
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression

from config import *
import time
from utils import PreProcessImg

ClassName = {
    "good": 1,
    "head_down": 2,
    "lean_left" : 3,
    "lean_right" : 4,
    "slouch" : 5,
    "too_close" : 6,
    "too_far" : 7,
}

def loadDataset():
    x = []
    y = []
    for class_name, label in ClassName.items():
        class_path = os.path.join(DATASET_PATH, class_name)
        for img_name in os.listdir(class_path):
            if not img_name.lower().endswith((".jpg", ".jpeg", ".png")):
                continue
            img_path = os.path.join(class_path, img_name)
            img = cv2.imread(img_path)
            if img is None:
                continue
            img = PreProcessImg(img)
            x.append(img)
            y.append(label)
    return x, y

x, y = loadDataset()
x = np.array(x, dtype=np.float32)
y = np.array(y, dtype=np.int32)


# print("X Shape :", x.shape)
# print("y Shape :", y.shape)

# print("Feature Shape :", x[0].shape)
# print("First Label :", y[0])
# print("done")
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)
# print("Training Samples :", len(x_train))
# print("Testing Samples  :", len(x_test))
models = {
    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        random_state=RANDOM_STATE
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=RANDOM_STATE
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=RANDOM_STATE
    ),

    "KNN": KNeighborsClassifier(
        n_neighbors=5
    ),

    "SVM": SVC(
        kernel="rbf",
        C=1.0,
        gamma="scale"
    )
}

best_model = None
best_model_name = ""
best_accuracy = 0

for model_name, model in models.items():
    print("="*60)
    print(f"Training {model_name}...")
    
    start_time = time.time()
    model.fit(x_train, y_train)
    end_time = time.time()
    training_time = end_time - start_time
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    print(f"Accuracy of {model_name}: {accuracy:.4f}")
    print(f"Training time for {model_name}: {training_time:.2f} seconds")
    print("\nClassification Report")
    print(classification_report(y_test, predictions))
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_model_name = model_name
        
print("\n" + "=" * 60)
print(f"Best Model : {best_model_name}")
print(f"Best Accuracy : {best_accuracy:.4f}")

with open(MODEL_DIR/"posture_model_ver_1.pkl", "wb") as file:
    pickle.dump(best_model, file)
    
print(f"Model saved succesful: {best_model_name} at {MODEL_DIR/'posture_model_ver_1.pkl'}")