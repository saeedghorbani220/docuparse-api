import os
from io import BytesIO

from PIL import Image, ImageOps


class OCRService:
    def __init__(self) -> None:
        try:
            import pytesseract
        except ImportError:
            pytesseract = None
        try:
            import pypdfium2
        except ImportError:
            pypdfium2 = None
        self._pytesseract = pytesseract
        self._pypdfium2 = pypdfium2
        self._language = os.getenv("DOcupARSE_OCR_LANG", "eng+fas")

    def _available_language(self) -> str:
        if self._pytesseract is None:
            raise RuntimeError("OCR dependencies are not installed")
        try:
            languages = self._pytesseract.get_languages(config="")
        except (OSError, RuntimeError):
            languages = []
        requested = self._language.split("+")
        selected = [language for language in requested if language in languages]
        return "+".join(selected) if selected else ("eng" if "eng" in languages else "osd")

    @staticmethod
    def _prepare(image: Image.Image) -> Image.Image:
        grayscale = ImageOps.grayscale(image)
        return ImageOps.autocontrast(grayscale)

    def _image_text(self, image: Image.Image) -> str:
        return self._pytesseract.image_to_string(
            self._prepare(image),
            lang=self._available_language(),
            config="--psm 6",
        )

    def extract_text(self, content: bytes, content_type: str) -> str:
        if self._pytesseract is None:
            raise RuntimeError("OCR dependencies are not installed")
        if content_type == "application/pdf":
            if self._pypdfium2 is None:
                raise RuntimeError("PDF support is not installed")
            try:
                pdf = self._pypdfium2.PdfDocument(content)
                pages = [pdf[index].render(scale=2).to_pil() for index in range(len(pdf))]
            except Exception as exc:
                raise ValueError("The uploaded PDF is invalid or unreadable") from exc
            if not pages:
                raise ValueError("The uploaded PDF has no pages")
            return "\n".join(self._image_text(page) for page in pages)
        try:
            with Image.open(BytesIO(content)) as image:
                return self._image_text(image)
        except Exception as exc:
            raise ValueError("The uploaded image is invalid or unreadable") from exc
