from paddleocr import PaddleOCR
import numpy as np
import cv2


class OCRService:
    def __init__(self, lang: str = "en"):
        self.ocr = PaddleOCR(use_textline_orientation=True, lang=lang)

    def _load_image(self, image_input):
        if isinstance(image_input, str):
            image = cv2.imread(image_input)
        elif isinstance(image_input, bytes):
            np_arr = np.frombuffer(image_input, np.uint8)
            image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        else:
            raise ValueError("Unsupported image input type")

        if image is None:
            raise ValueError("Failed to load image")

        return image

    def extract_text(self, image_input):
        image = self._load_image(image_input)
        result = self.ocr.predict(image)
        res = result[0] 
        rec_texts = res['rec_texts']
        return {'extracted_text': rec_texts}