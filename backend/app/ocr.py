import io
from typing import Optional
from PIL import Image, ImageOps, ImageFilter
import pytesseract

def allowed_image(content_type: Optional[str]) -> bool:
    if not content_type:
        return False
    return content_type.lower() in ("image/png", "image/jpeg", "image/jpg")

def ocr_image(image_bytes: bytes, lang: str = "eng") -> str:
    # Basic pre-processing for better OCR
    img = Image.open(io.BytesIO(image_bytes))
    img = ImageOps.exif_transpose(img)  # auto-orient
    img = img.convert("L")  # grayscale
    img = img.filter(ImageFilter.MedianFilter())
    # Optional: increase contrast/brightness if needed (kept minimal for simplicity)
    text = pytesseract.image_to_string(img, lang=lang)
    return text.strip()
