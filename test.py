from paddleocr import PaddleOCR
ocr = PaddleOCR(lang="en")
print(ocr.ocr("test.jpg"))