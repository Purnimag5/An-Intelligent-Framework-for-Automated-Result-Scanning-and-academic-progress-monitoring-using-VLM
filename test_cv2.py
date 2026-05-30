import cv2
import numpy as np
import easyocr
import re

def test(path):
    print(f"Reading {path}")
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    h, w = img.shape
    img = cv2.resize(img, (w * 2, h * 2), interpolation=cv2.INTER_CUBIC)
    
    img = cv2.adaptiveThreshold(
        img, 255, 
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 
        15, 10
    )
    img = cv2.copyMakeBorder(img, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)
    
    cv2.imwrite('uploads/test_opencv.png', img)
    
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext('uploads/test_opencv.png')
    text = " ".join([res[1] for res in results])
    text = re.sub(r'\s+', ' ', text.strip())
    print(text)

test('uploads/3.jpeg')
