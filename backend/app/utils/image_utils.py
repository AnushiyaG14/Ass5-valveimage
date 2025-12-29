import cv2
import numpy as np
import pytesseract
import re

# ✅ IMPORTANT: set this ONCE in backend
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# --------------------------------------------------
# Image decoding
# --------------------------------------------------
def decode_image(image_bytes):
    img_array = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    return img


# --------------------------------------------------
# Global preprocessing (before YOLO)
# --------------------------------------------------
def preprocess_global(img):
    """
    Handles lighting, glare, contrast globally
    """
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
    gray = clahe.apply(gray)

    gray = cv2.bilateralFilter(gray, 9, 75, 75)

    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


# --------------------------------------------------
# ROI-wise enhancement (CRITICAL)
# --------------------------------------------------
def preprocess_roi(roi):
    """
    Strong OCR enhancement per detected region
    """
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY) 

    gray = cv2.resize(gray, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_CUBIC)

    gray = cv2.GaussianBlur(gray, (3, 3), 0)

    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        7
    )

    kernel = np.ones((2, 2), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

    return thresh


# --------------------------------------------------
# OCR extraction
# --------------------------------------------------
def run_ocr(img):
    """
    Domain-aware OCR config for valves & nameplates
    """
    config = (
        "--oem 3 "
        "--psm 6 "
        "-c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "abcdefghijklmnopqrstuvwxyz0123456789-./:"
    )

    text = pytesseract.image_to_string(img, config=config)
    return text


# --------------------------------------------------
# Post-processing
# --------------------------------------------------
def clean_text(text):
    lines = text.splitlines()
    cleaned = []

    for line in lines:
        line = re.sub(r"[^A-Za-z0-9\-./: ]", "", line)
        line = re.sub(r"\s{2,}", " ", line).strip()
        if len(line) > 2:
            cleaned.append(line)

    return "\n".join(cleaned)
