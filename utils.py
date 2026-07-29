import cv2
import numpy as np
from config import IMAGE_SIZE

def PreProcessImg(Image):
    Image = cv2.resize(Image, IMAGE_SIZE)
    Image = cv2.cvtColor(Image, cv2.COLOR_BGR2RGB)
    Image = Image.astype(np.float32) / 255.0
    Image = Image.flatten()
    return Image