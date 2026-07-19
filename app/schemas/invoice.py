from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class InvoiceItem(BaseModel):
    description: str
    quantity: Decimal = Field(default=Decimal("1"), ge=0)
    unit_price: Decimal | None = Field(default=None, ge=0)
    total: Decimal | None = Field(default=None, ge=0)


class InvoiceDocument(BaseModel):
    document_type: str = "invoice_or_receipt"
    invoice_number: str | None = None
    invoice_date: date | None = None
    vendor: str | None = None
    currency: str | None = None
    subtotal: Decimal | None = Field(default=None, ge=0)
    tax: Decimal | None = Field(default=None, ge=0)
    total: Decimal | None = Field(default=None, ge=0)
    items: list[InvoiceItem] = Field(default_factory=list)
    raw_text: str = ""
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)


class OCRResponse(BaseModel):
    filename: str
    result: InvoiceDocument
    processing_ms: float
