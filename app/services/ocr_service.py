from pathlib import Path

from PIL import Image, ImageOps


class OCRService:
    def __init__(self) -> None:
        try:
            import pytesseract
        except ImportError:
            pytesseract = None
        self._pytesseract = pytesseract

    def extract_text(self, content: bytes) -> str:
        if self._pytesseract is None:
            raise RuntimeError("OCR dependencies are not installed")
        image_path = Path("/tmp/docuparse-input")
        image_path.write_bytes(content)
        with Image.open(image_path) as image:
            prepared = ImageOps.grayscale(image)
            prepared = ImageOps.autocontrast(prepared)
            return self._pytesseract.image_to_string(prepared, lang="eng")
