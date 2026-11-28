from src.extraction.invoice_pipeline import process_invoice_document
import pytest

@pytest.mark.parametrize(
    "file_path, expected_supplier, expected_total",
    [
        (
            "data/raw/samples/sample_invoice.txt",
            "SAHAB OFFICE SUPPLIES",
            43.05,
        ),
        (
            "data/raw/samples/sample_invoice.docx",
            "Oman AI Research Center",
            430.50,
        ),
        (
            "data/raw/samples/sample_invoice.png",
            "SAHAB OFFICE SUPPLIES",
            43.05,
        ),
        (
            "data/raw/samples/sample_invoice.jpg",
            "SAHAB OFFICE SUPPLIES",
            43.05,
        ),
        (
            "data/raw/samples/sample_invoice.jpeg",
            "SAHAB OFFICE SUPPLIES",
            43.05,
        ),
    ],
)
def test_process_invoice_from_other_formats(
    file_path,
    expected_supplier,
    expected_total,
):
    """Test invoice processing with non-PDF document formats."""

    invoice = process_invoice_document(file_path)

    assert invoice.supplier_name == expected_supplier
    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.total_amount == expected_total
    assert invoice.currency == "OMR"


def test_process_digital_invoice_pdf():
    """Test invoice processing with a digital PDF."""

    invoice = process_invoice_document(
        "data/raw/samples/sample_invoice_digital.pdf"
    )

    assert invoice.supplier_name == "SAHAB OFFICE SUPPLIES"
    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.total_amount == 43.05
    assert invoice.currency == "OMR"


def test_process_scanned_invoice_pdf():
    """Test invoice processing with a scanned PDF."""

    invoice = process_invoice_document(
        "data/raw/samples/sample_invoice.pdf"
    )

    assert invoice.supplier_name == "SAHAB OFFICE SUPPLIES"
    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.total_amount == 43.05
    assert invoice.currency == "OMR"