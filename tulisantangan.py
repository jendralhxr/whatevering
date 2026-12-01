import cv2
import numpy as np
import pytesseract
import matplot
from paddleocr import PaddleOCR

# 1. Load image and apply thresholding (produces a NumPy ndarray)
img = cv2.imread('tulisantangan.png', cv2.IMREAD_GRAYSCALE)
_, thresholded_np = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY)

# Verify type
print(type(thresholded_np))  # <class 'numpy.ndarray'>


# 2. PyTesseract with NumPy array
# Accepts 2D grayscale (H, W) or 3D RGB/BGR (H, W, C) arrays directly
text_tesseract = pytesseract.image_to_string(thresholded_np, lang="eng")
print("PyTesseract Output:", text_tesseract.strip())


# 3. PaddleOCR with NumPy array
# Accepts 2D grayscale or 3D arrays directly
ocr = PaddleOCR(use_angle_cls=True, lang="en")
result_paddle = ocr.ocr(thresholded_np, cls=True)

if result_paddle and result_paddle[0]:
    for line in result_paddle[0]:
        print(f"PaddleOCR Output: {line[1][0]} (Confidence: {line[1][1]:.2f})")