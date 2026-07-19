# DocuParse API

A FastAPI service that extracts structured invoice and receipt data from images.
It applies image preprocessing, OCR, and deterministic field parsing, returning validated JSON.

## Features

- JPEG, PNG, and TIFF upload support
- PDF rasterization with `pypdfium2`
- English and Persian OCR configuration via `DOCUPARSE_OCR_LANG` (default: `eng+fas`)
- OpenCV/Pillow-ready OCR pipeline
- Invoice number, date, tax, total, and raw text extraction
- Pydantic response validation
- File type and 10 MB size validation
- Health endpoint and automatic OpenAPI docs
- Unit-tested parser
- Docker image with Tesseract OCR

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs.

Run tests:

```bash
pytest -q
```

## API

```bash
curl -X POST http://127.0.0.1:8000/api/v1/documents/parse \
  -F 'file=@receipt.png'
```

Example response:

```json
{
  "filename": "receipt.png",
  "result": {
    "document_type": "invoice_or_receipt",
    "invoice_number": "INV-42",
    "invoice_date": "2026-07-20",
    "vendor": "Example Store",
    "currency": null,
    "subtotal": null,
    "tax": 8.50,
    "total": 93.50,
    "items": [],
    "raw_text": "...",
    "confidence": 0.85
  },
  "processing_ms": 123.4
}
```

## Roadmap

- PDF rasterization
- Persian Tesseract language pack and locale-aware parsing
- Better line-item extraction
- Redis background jobs
- MySQL persistence
- Telegram bot interface
- API keys, rate limiting, and deployment configuration

## License

MIT
