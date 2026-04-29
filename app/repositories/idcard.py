from sqlalchemy import select
from app.services.ocr_service import OCRService

ocr_service = OCRService(lang="en")


async def extract_idcard_info(image_input):
    return ocr_service.extract_text(image_input)
