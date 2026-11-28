from pathlib import Path
from datetime import date
import pytest

from src.extraction.invoice_extractor import (
    extract_invoice_data,
    parse_invoice_date,
)


# Locate the sample invoice
SAMPLE_INVOICE_PATH = (
    Path(__file__).parent.parent
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.txt"
)


def test_extract_invoice_successfully():
    """Verify that all invoice fields are extracted correctly."""

    text = SAMPLE_INVOICE_PATH.read_text(encoding="utf-8")

    invoice = extract_invoice_data(text)

    assert invoice.supplier_name == "SAHAB OFFICE SUPPLIES"
    assert invoice.invoice_number == "INV-2026-001"
    assert str(invoice.invoice_date) == "2026-11-15"
    assert invoice.customer_name == "Oman AI Research Center"
    assert invoice.subtotal == 41.00
    assert invoice.vat_amount == 2.05
    assert invoice.total_amount == 43.05
    assert invoice.currency == "OMR"


def test_missing_invoice_number():
    """Verify that a missing invoice number raises ValueError."""

    text = """
    SAHAB OFFICE SUPPLIES
    Invoice Date: 15 November 2026
    Customer: Oman AI Research Center
    Subtotal: 41.00 OMR
    VAT (5%): 2.05 OMR
    TOTAL: 43.05 OMR
    """

    with pytest.raises(ValueError, match="invoice_number"):
        extract_invoice_data(text)


def test_invalid_invoice_date():
    """Verify that an invalid invoice date is rejected."""

    text = """
    SAHAB OFFICE SUPPLIES
    Invoice Number: INV-2026-001
    Invoice Date: 35 November 2026
    Customer: Oman AI Research Center
    Subtotal: 41.00 OMR
    VAT (5%): 2.05 OMR
    TOTAL: 43.05 OMR
    """

    with pytest.raises(ValueError):
        extract_invoice_data(text)

@pytest.mark.parametrize(
    "date_text, expected_date",
    [
        ("15 November 2026", date(2026, 11, 15)),
        ("2026-11-20", date(2026, 11, 20)),
        ("15/11/2026", date(2026, 11, 15)),
        ("15-11-2026", date(2026, 11, 15)),
    ],
)
def test_parse_invoice_date_supported_formats(
    date_text,
    expected_date,
):
    """Test supported invoice date formats."""

    result = parse_invoice_date(date_text)

    assert result == expected_date


@pytest.mark.parametrize(
    "date_text",
    [
        "35 November 2026",
        "2026-13-01",
        "31/02/2026",
        "not a date",
    ],
)
def test_parse_invoice_date_invalid_formats(date_text):
    """Test that invalid invoice dates are rejected."""

    with pytest.raises(
        ValueError,
        match="Unsupported invoice date format",
    ):
        parse_invoice_date(date_text)