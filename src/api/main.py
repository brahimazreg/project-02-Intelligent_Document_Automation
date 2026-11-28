

import tempfile
from pathlib import Path
import logging
from fastapi import FastAPI, File, HTTPException, UploadFile

from src.extraction.invoice_pipeline import process_invoice_document

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Intelligent Document Automation API",
    description="API for automated invoice document processing.",
    version="1.0.0",
)

SUPPORTED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg", ".txt", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@app.get("/")
def health_check():
    """
    Check whether the API is running.
    """
    return {
        "status": "healthy",
        "message": "Intelligent Document Automation API is running.",
    }


@app.post("/process-invoice")
async def process_invoice(
    file: UploadFile = File(...),
    language: str = "eng",
):
    """
    Upload an invoice and return its extracted and validated data.
    """
    extension = Path(file.filename or "").suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file format: {extension}",
        )

    if language not in {"eng", "fra", "ara"}:
        raise HTTPException(
            status_code=400,
            detail="Language must be eng, fra, or ara.",
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension,
        ) as temp_file:
            temp_path = Path(temp_file.name)
            total_size = 0
            while chunk := await file.read(1024 * 1024):
                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File is too large. Maximum allowed size is 10 MB.",
                    )

            temp_file.write(chunk)
            if total_size == 0:
                raise HTTPException(
                    status_code=400,
                    detail="Uploaded file is empty.",
                )

            while chunk := await file.read(1024 * 1024):
                total_size += len(chunk)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File is too large. Maximum allowed size is 10 MB.",
                    )

                temp_file.write(chunk)

        invoice = process_invoice_document(
            temp_path,
            language=language,
        )

        return invoice.model_dump(mode="json")

    except HTTPException:
        raise

    except Exception:
        logger.exception("Invoice processing failed")

        raise HTTPException(
            status_code=422,
            detail="Invoice processing failed. Please check the document and try again.",
        ) from None

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()

        await file.close()
