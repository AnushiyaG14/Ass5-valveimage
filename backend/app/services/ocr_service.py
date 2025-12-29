import cv2, os
import numpy as np
import tensorflow as tf
#from tensorflow.keras.models import load_model
from ultralytics import YOLO

from app.utils.image_utils import (
    decode_image,
    preprocess_global,
    preprocess_roi,
    run_ocr,
    clean_text
)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "region_text_detector.h5")

# 🔑 CRITICAL: legacy loader
region_model = tf.compat.v1.keras.models.load_model(
    MODEL_PATH,
    compile=False
)

yolo_model = YOLO("yolov8n.pt")

def detect_regions_cnn(img):
    img = cv2.resize(img, (128, 128))
    img = img.mean(axis=2, keepdims=True) / 255.0
    img = img.reshape(1, 128, 128, 1)

    pred = region_model.predict(img, verbose=0)
    return pred[0][0] > 0.5

# -----------------------------
# Region detection (FALLBACK)
# -----------------------------
def detect_regions_yolo(image):
    results = yolo_model(image, conf=0.25)
    regions = []

    for r in results:
        for box in r.boxes.xyxy.cpu().numpy():
            x1, y1, x2, y2 = map(int, box)
            roi = image[y1:y2, x1:x2]
            if roi.size > 0:
                regions.append(roi)

    return regions


# -----------------------------
# Unified region detection
# -----------------------------
def detect_text_regions(image_bytes):
    image = decode_image(image_bytes)
    image = preprocess_global(image)

    results = yolo_model(image, conf=0.25)
    regions = []

    for r in results:
        for box in r.boxes.xyxy.cpu().numpy():
            x1, y1, x2, y2 = map(int, box)
            roi = image[y1:y2, x1:x2]

            if roi.size == 0:
                continue

            # CNN validation
            if cnn_accepts_region(roi):
                regions.append(roi)

    return regions

# -----------------------------
# OCR extraction
# -----------------------------
def extract_text_from_regions(regions):
    all_text = []

    for roi in regions:
        processed = preprocess_roi(roi)
        text = run_ocr(processed)
        text = clean_text(text)

        if text:
            all_text.append(text)

    return "\n".join(all_text)
