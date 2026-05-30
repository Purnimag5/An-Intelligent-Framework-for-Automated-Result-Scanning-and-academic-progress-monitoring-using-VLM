from paddleocr import PaddleOCR
import re

def test(path):
    print(f"Reading {path}")
    ocr = PaddleOCR(use_angle_cls=True, lang='en')
    # PaddleOCR expects the raw image, it has its own good pre-processing
    result = ocr.ocr(path, cls=True)
    
    # result is a list of lines. Each line is a tuple (bounding_box, (text, confidence))
    text_blocks = []
    if result and result[0]:
        for line in result[0]:
            text_blocks.append(line[1][0])
            
    text = " ".join(text_blocks)
    text = re.sub(r'\s+', ' ', text.strip())
    print("OCR TEXT:", text)

test('uploads/3.jpeg')
