from pathlib import Path

from src.extraction.txt_docx_processor import (
    extract_text_from_txt,
    extract_text_from_docx,
)
from src.ocr.ocr_engine import extract_text_from_image
from src.ocr.pdf_processor import extract_text_from_pdf


def extract_text_from_document(
    file_path: str | Path,
    language: str = "eng",
) -> str:
    """
    Extract text from a supported document format.

    Supported formats:
        PDF, PNG, JPG, JPEG, TXT, DOCX
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Document not found: {file_path}"
        )

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(
            file_path,
            language=language,
        )

    elif extension in {".png", ".jpg", ".jpeg"}:
        return extract_text_from_image(
            file_path,
            language=language,
        )

    elif extension == ".txt":
        return extract_text_from_txt(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError(
            f"Unsupported document format: {extension}"
        )