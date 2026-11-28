import os

import pytesseract


def configure_tesseract() -> None:
    """
    Configure the Tesseract executable.

    If TESSERACT_CMD is defined, use the specified executable.
    Otherwise, allow pytesseract to use the system PATH.
    """

    tesseract_path = os.getenv("TESSERACT_CMD")

    if tesseract_path:
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
