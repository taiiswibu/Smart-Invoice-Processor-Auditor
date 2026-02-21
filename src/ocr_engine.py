import numpy as np
from paddleocr import PaddleOCR


class OCREngine:
    _instance = None
    _ocr = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)

            # init OCR — KHÔNG truyền param
            cls._ocr = PaddleOCR()

        return cls._instance

    def extract_raw(self, img):
        try:
            result = self._ocr.ocr(img)
            return result or []
        except Exception as e:
            print("OCR ERROR:", e)
            return []

    def extract_text(self, img):
        result = self.extract_raw(img)

        texts = []
        for line in result:
            if not line:
                continue
            for word in line:
                texts.append(word[1][0])

        return "\n".join(texts)

    def extract_full(self, img):
        result = self.extract_raw(img)

        data = []
        for line in result:
            if not line:
                continue

            for word in line:
                box, (text, score) = word
                data.append({
                    "text": text,
                    "confidence": float(score),
                    "box": np.array(box).tolist()
                })

        return data
