from io import BytesIO
from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image
from src.config.settings import configure_tesseract

# Configure Tesseract
configure_tesseract()


def extract_text_from_pdf(
    pdf_path: str | Path,
    language: str = "eng",
) -> str:
    """
    Extract text from a PDF.

    Uses direct text extraction for digital PDFs
    and OCR for scanned PDF pages.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("The provided file is not a PDF.")

    extracted_pages = []

    with pymupdf.open(pdf_path) as pdf:

        for page in pdf:

            # First, try direct text extraction
            page_text = page.get_text().strip()

            if page_text:
                print("Using direct PDF text extraction.")

            else:
                # If no text exists, use OCR
                print("Scanned page detected. Applying OCR.")

                pixmap = page.get_pixmap(dpi=200)  # renders the page into pixels.dpi=200: specifies the rendering resolution.

                image_bytes = pixmap.tobytes("png")  # tobytes("png") converts pixmap into PNG-encoded image data.

                image = Image.open(
                    BytesIO(image_bytes)  # BytesIO makes bytes behave like a file that can be read from memory.
                )  

                page_text = pytesseract.image_to_string( # Tesseract receives the image and recognizes its characters.
                    image,
                    lang=language,
                ).strip()

            extracted_pages.append(page_text)

    return "\n".join(extracted_pages).strip()