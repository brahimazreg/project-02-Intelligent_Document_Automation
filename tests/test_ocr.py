from pathlib import Path

from src.ocr.ocr_engine import extract_text_from_image


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SAMPLE_IMAGE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.png"
)


def test_ocr_extracts_invoice_number():
    extracted_text = extract_text_from_image(SAMPLE_IMAGE)

    assert "INV-2026-001" in extracted_text


def test_ocr_extracts_total():
    extracted_text = extract_text_from_image(SAMPLE_IMAGE)

    assert "43.05 OMR" in extracted_text
