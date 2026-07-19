from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_upload_rejects_unsupported_type() -> None:
    response = client.post(
        "/api/v1/documents/parse",
        files={"file": ("notes.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 415


def test_pdf_is_sent_to_ocr_service(monkeypatch) -> None:
    from app.api import routes

    monkeypatch.setattr(
        routes.ocr_service,
        "extract_text",
        lambda content, content_type: "Total: $10",
    )
    response = client.post(
        "/api/v1/documents/parse",
        files={"file": ("receipt.pdf", b"%PDF-test", "application/pdf")},
    )
    assert response.status_code == 200
    assert response.json()["result"]["total"] == "10.00"
