from pathlib import Path
from src.config.settings import configure_tesseract
import pytesseract
from PIL import Image


# Configure Tesseract
configure_tesseract()


def extract_text_from_image(
    image_path: str | Path,
    language: str = "eng",
) -> str:
    """
    Extract text from an image using Tesseract OCR.

    Args:
        image_path: Path to the image file.
        language: OCR language (eng, fra, ara).

    Returns:
        Extracted text as a string.
    """

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image file not found: {image_path}"
        )

    with Image.open(image_path) as image:
        extracted_text = pytesseract.image_to_string(
            image,
            lang=language,
        )

    return extracted_text.strip()