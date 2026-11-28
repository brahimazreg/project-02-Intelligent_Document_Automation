from pathlib import Path

from src.extraction.txt_docx_processor import (
    extract_text_from_txt,
    extract_text_from_docx,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SAMPLES_DIR = PROJECT_ROOT / "data" / "raw" / "samples"


def test_extract_text_from_txt():
    txt_path = SAMPLES_DIR / "sample_invoice.txt"

    extracted_text = extract_text_from_txt(txt_path)

    assert "INV-2026-001" in extracted_text
    assert "43.05 OMR" in extracted_text

def test_extract_text_from_docx():
    docx_path = SAMPLES_DIR / "sample_invoice.docx"

    extracted_text = extract_text_from_docx(docx_path)

    assert "INV-2026-001" in extracted_text
    assert "Oman AI Research Center" in extracted_text
    assert "AI Consulting Services" in extracted_text
    assert "20.50 OMR" in extracted_text