from app.services.parser_service import parse_invoice_text


def test_parse_invoice_text_extracts_core_fields() -> None:
    result = parse_invoice_text(
        "Example Store Invoice #INV-42 Date 2026-07-20 Tax: $8.50 Total: $93.50"
    )
    assert result.invoice_number == "INV-42"
    assert str(result.invoice_date) == "2026-07-20"
    assert result.tax == 8.50
    assert result.total == 93.50
    assert result.confidence > 0.5


def test_parse_invoice_text_handles_empty_input() -> None:
    result = parse_invoice_text("")
    assert result.invoice_number is None
    assert result.total is None
    assert result.confidence == 0.25
