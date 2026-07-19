import re
from datetime import date
from decimal import Decimal, InvalidOperation

from app.schemas.invoice import InvoiceDocument

_AMOUNT = r"(?:\$|USD\s*)?(\d+[,.]?\d{0,2})"


def _amount(value: str) -> Decimal | None:
    try:
        return Decimal(value.replace(",", "")).quantize(Decimal("0.01"))
    except InvalidOperation:
        return None


def parse_invoice_text(text: str) -> InvoiceDocument:
    normalized = " ".join(text.split())
    number = re.search(
        r"(?:invoice|receipt|رقم)\s*(?:#|no\.?|number)?\s*([A-Z0-9\-/]+)",
        normalized,
        re.I,
    )
    date_match = re.search(r"\b(20\d{2}[-/]\d{1,2}[-/]\d{1,2})\b", normalized)
    total_match = re.search(
        r"(?:grand\s+total|total|مبلغ\s*کل)\s*[:\-]?\s*" + _AMOUNT,
        normalized,
        re.I,
    )
    tax_match = re.search(r"(?:tax|vat|مالیات)\s*[:\-]?\s*" + _AMOUNT, normalized, re.I)
    vendor = normalized.split("invoice", 1)[0].strip(" :-")[:120] or None
    parsed_date = None
    if date_match:
        try:
            parsed_date = date.fromisoformat(date_match.group(1).replace("/", "-"))
        except ValueError:
            pass
    total = _amount(total_match.group(1)) if total_match else None
    tax = _amount(tax_match.group(1)) if tax_match else None
    fields_found = sum(value is not None for value in (number, parsed_date, total, tax))
    confidence = min(0.95, 0.25 + fields_found * 0.15 + (0.15 if text.strip() else 0))
    return InvoiceDocument(
        invoice_number=number.group(1) if number else None,
        invoice_date=parsed_date,
        vendor=vendor,
        total=total,
        tax=tax,
        raw_text=text,
        confidence=confidence,
    )
