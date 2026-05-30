from PIL import Image, ImageEnhance, ImageFilter
import pytesseract
import re

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def test(path, threshold):
    img = Image.open(path)
    img = img.resize((img.width * 2, img.height * 2), Image.Resampling.LANCZOS)
    padded = Image.new('L', (img.width + 40, img.height + 40), color=255)
    padded.paste(img.convert('L'), (20, 20))
    img = padded
    
    img = img.point(lambda p: 255 if p > threshold else 0)
    
    text = pytesseract.image_to_string(img, config='--oem 3 --psm 4', lang='eng')
    text = re.sub(r'\s+', ' ', text.strip())
    print(f"Threshold {threshold}: {text}")

test('uploads/3.jpeg', 100)
test('uploads/3.jpeg', 128)
test('uploads/3.jpeg', 150)
test('uploads/3.jpeg', 180)
test('uploads/3.jpeg', 200)
