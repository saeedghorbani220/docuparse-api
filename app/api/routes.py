from time import perf_counter

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.invoice import OCRResponse
from app.services.ocr_service import OCRService
from app.services.parser_service import parse_invoice_text

router = APIRouter(tags=["documents"])
ocr_service = OCRService()
_ALLOWED = {"image/jpeg", "image/png", "image/tiff", "application/pdf"}
_MAX_BYTES = 10 * 1024 * 1024


@router.post("/documents/parse", response_model=OCRResponse)
async def parse_document(file: UploadFile = File(...)) -> OCRResponse:  # noqa: B008
    if file.content_type not in _ALLOWED:
        raise HTTPException(
            status_code=415,
            detail="Only JPEG, PNG, TIFF, and PDF files are supported",
        )
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded file is empty")
    if len(content) > _MAX_BYTES:
        raise HTTPException(status_code=413, detail="File size must not exceed 10 MB")
    if file.content_type == "application/pdf":
        raise HTTPException(
            status_code=501,
            detail="PDF rasterization will be enabled in the next release",
        )
    started = perf_counter()
    try:
        text = ocr_service.extract_text(content)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return OCRResponse(
        filename=file.filename or "document",
        result=parse_invoice_text(text),
        processing_ms=round((perf_counter() - started) * 1000, 2),
    )
