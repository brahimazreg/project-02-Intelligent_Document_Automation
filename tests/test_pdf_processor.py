from pathlib import Path

from src.ocr.pdf_processor import extract_text_from_pdf


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SAMPLES_DIR = PROJECT_ROOT / "data" / "raw" / "samples"


def test_scanned_pdf_uses_ocr():
    pdf_path = SAMPLES_DIR / "sample_invoice.pdf"

    extracted_text = extract_text_from_pdf(pdf_path)

    assert "INV-2026-001" in extracted_text
    assert "43.05 OMR" in extracted_text


def test_digital_pdf_extracts_text():
    pdf_path = SAMPLES_DIR / "sample_invoice_digital.pdf"

    extracted_text = extract_text_from_pdf(pdf_path)

    assert "Oman AI Research Center" in extracted_text
    assert "INV-2026-001" in extracted_text
    assert "43.05 OMR" in extracted_text