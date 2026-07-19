from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="DocuParse API",
    version="0.1.0",
    description="Extract structured invoice and receipt data from images and PDFs.",
)
app.include_router(router, prefix="/api/v1")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "docuparse-api", "version": app.version}
