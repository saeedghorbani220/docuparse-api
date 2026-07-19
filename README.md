# DocuParse API

<p align="center">
  <strong>تبدیل فاکتور و رسید به JSON، با OCR فارسی و انگلیسی</strong><br>
  <em>Turn invoices and receipts into clean, validated JSON.</em>
</p>

<p align="center">
  <a href="https://github.com/saeedghorbani220/docuparse-api">GitHub</a> •
  <a href="#فارسی">راهنمای فارسی</a> •
  <a href="#english">English</a> •
  <a href="#api-usage">API Usage</a>
</p>

---

## فارسی

### DocuParse چیست؟

**DocuParse API** یک سرویس سبک و قابل توسعه برای تبدیل تصویر فاکتور، رسید و اسناد مالی به دادهٔ ساختاریافته است.
فایل را ارسال می‌کنید و API متن OCR و فیلدهای قابل استفاده در نرم‌افزار را به‌صورت JSON برمی‌گرداند.

این پروژه برای کسب‌وکارهای ایرانی، فروشگاه‌ها، حسابداری، انبارداری و توسعه‌دهندگانی ساخته شده که می‌خواهند اطلاعات فاکتورهای فارسی و انگلیسی را بدون ورود دستی داده استخراج کنند.

### قابلیت‌ها

- پشتیبانی از تصویرهای `JPEG`، `PNG` و `TIFF`
- پشتیبانی واقعی از فایل‌های `PDF`
- OCR فارسی و انگلیسی با Tesseract
- تنظیم زبان OCR با متغیر محیطی
- پیش‌پردازش تصویر با Pillow
- استخراج شماره فاکتور، تاریخ، مالیات، مبلغ کل و متن خام
- خروجی معتبر و مستند با Pydantic
- محدودیت نوع و حجم فایل برای استفادهٔ امن‌تر
- مستندات خودکار Swagger/OpenAPI
- تست‌های واحد و API
- اجرای آسان با Docker
- مناسب برای اتصال به ربات تلگرام، پنل فروش، ERP و سرویس‌های حسابداری

### مسیر کاری پروژه

```text
تصویر یا PDF فاکتور
        ↓
پیش‌پردازش تصویر
        ↓
OCR فارسی / انگلیسی
        ↓
استخراج فیلدهای مهم
        ↓
JSON معتبر برای استفاده در نرم‌افزار
```

### شروع سریع برای توسعه‌دهندهٔ ایرانی

```bash
git clone https://github.com/saeedghorbani220/docuparse-api.git
cd docuparse-api

python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'

uvicorn app.main:app --reload
```

سپس مستندات API را باز کنید:

```text
http://127.0.0.1:8000/docs
```

### اجرای تست‌ها

```bash
pytest -q
ruff check .
```

### تنظیم زبان OCR

زبان پیش‌فرض OCR برابر `eng+fas` است. برای تغییر آن:

```bash
export DOCUPARSE_OCR_LANG=fas+eng
```

اگر زبان فارسی روی سیستم نصب نباشد، سرویس در صورت امکان به زبان انگلیسی fallback می‌کند.
در اجرای Docker، بستهٔ زبان فارسی نیز در image نصب می‌شود.

### استفاده در ایران

می‌توانید DocuParse را به این سرویس‌ها متصل کنید:

- ربات تلگرام برای دریافت عکس فاکتور
- پنل فروشگاه و فروش آنلاین
- سیستم حسابداری و انبارداری
- ثبت خودکار فاکتورهای خرید
- تبدیل رسیدهای بانکی به داده
- استخراج اطلاعات از اسناد فارسی و انگلیسی
- API داخلی برای تیم مالی یا پشتیبانی

> این پروژه یک پایهٔ فنی است و برای محیط production باید احراز هویت، rate limiting، لاگ‌گیری امن و سیاست حذف فایل‌های حساس به آن اضافه شود.

---

## English

### What is DocuParse?

**DocuParse API** is a lightweight, extensible FastAPI service for turning invoice and receipt images or PDFs into structured, validated JSON.

It combines image preprocessing, Tesseract OCR, PDF rasterization, and deterministic field parsing in a clean API that can be integrated into accounting systems, back-office workflows, Telegram bots, and internal automation tools.

### Why this project?

Manual invoice entry is slow, repetitive, and error-prone. DocuParse provides a practical foundation for automating that workflow while keeping the API simple, testable, and easy to deploy.

### Features

- JPEG, PNG, and TIFF uploads
- Real PDF rasterization with `pypdfium2`
- Persian and English OCR support
- Configurable OCR language through `DOCUPARSE_OCR_LANG`
- Pillow-based image preprocessing
- Structured extraction of invoice number, date, tax, total, and raw text
- Pydantic-validated responses
- File type and 10 MB size validation
- Automatic Swagger/OpenAPI documentation
- Unit and API tests
- Docker support with Tesseract and Persian language data
- Clean foundation for Telegram bots, ERP systems, and accounting automation

### Quick start

```bash
git clone https://github.com/saeedghorbani220/docuparse-api.git
cd docuparse-api

python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'

uvicorn app.main:app --reload
```

Open the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Docker

```bash
docker build -t docuparse-api .
docker run --rm -p 8000:8000 docuparse-api
```

### API Usage

Parse an invoice image:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/documents/parse \
  -F 'file=@receipt.png'
```

Parse a PDF invoice:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/documents/parse \
  -F 'file=@invoice.pdf'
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
    "raw_text": "Invoice #INV-42 ...",
    "confidence": 0.85
  },
  "processing_ms": 123.4
}
```

### Project structure

```text
app/
├── api/          # FastAPI routes
├── schemas/      # Pydantic response models
└── services/     # OCR and invoice parsing logic

tests/            # Unit and API tests
Dockerfile        # Container image with Tesseract OCR
pyproject.toml    # Dependencies and tooling
```

### Roadmap

- More accurate Persian invoice parsing
- Line-item extraction with quantity and unit price
- Locale-aware Persian date and number handling
- Redis-backed background processing
- MySQL persistence
- Telegram bot interface
- API keys, authentication, and rate limiting
- Production deployment examples with Nginx
- Confidence evaluation on a representative invoice dataset

### Security and privacy

Do not upload real financial documents to a public or untrusted deployment.
For production use, add authentication, HTTPS, rate limiting, access logs without sensitive OCR content, encrypted storage where required, and an explicit file-retention policy.

### Contributing

1. Fork the repository.
2. Create a feature branch.
3. Add or update tests.
4. Run `pytest -q` and `ruff check .`.
5. Open a pull request with a clear description.

### License

MIT

---

Made for practical document automation — with first-class Persian OCR in mind.
