import easyocr
import re
from PIL import Image

def test(path):
    print(f"Reading {path}")
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(path)
    text = " ".join([res[1] for res in results])
    text = re.sub(r'\s+', ' ', text.strip())
    print(text)

test('uploads/6.jpeg')
