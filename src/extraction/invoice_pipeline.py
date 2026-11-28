from pathlib import Path

from src.extraction.document_router import extract_text_from_document
from src.extraction.invoice_extractor import extract_invoice_data
from src.extraction.invoice_schema import Invoice


def process_invoice_document(
    file_path: str | Path,
    language: str = "eng",
) -> Invoice:
    """
    Process an invoice from any supported document format.

    Steps:
    1. Extract text using the document router.
    2. Extract invoice information.
    3. Validate the information using Pydantic.
    """

    raw_text = extract_text_from_document(
        file_path,
        language=language,
    )

    invoice = extract_invoice_data(raw_text)

    return invoice