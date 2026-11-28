import pytest
from pydantic import ValidationError

from src.extraction.invoice_schema import Invoice


def test_valid_invoice():
    invoice = Invoice(
        supplier_name="SAHAB OFFICE SUPPLIES",
        invoice_number="INV-2026-001",
        invoice_date="2026-11-15",
        customer_name="Oman AI Research Center",
        subtotal=41.00,
        vat_amount=2.05,
        total_amount=43.05,
    )

    assert invoice.invoice_number == "INV-2026-001"
    assert invoice.total_amount == 43.05
    assert invoice.currency == "OMR"


def test_negative_total_is_rejected():
    with pytest.raises(ValidationError):
        Invoice(
            supplier_name="SAHAB OFFICE SUPPLIES",
            invoice_number="INV-2026-001",
            invoice_date="2026-11-15",
            customer_name="Oman AI Research Center",
            subtotal=41.00,
            vat_amount=2.05,
            total_amount=-43.05,
        )


def test_missing_invoice_number_is_rejected():
    with pytest.raises(ValidationError):
        Invoice(
            supplier_name="SAHAB OFFICE SUPPLIES",
            invoice_date="2026-11-15",
            customer_name="Oman AI Research Center",
            subtotal=41.00,
            vat_amount=2.05,
            total_amount=43.05,
        )
def test_inconsistent_total_is_rejected():
    with pytest.raises(ValidationError):
        Invoice(
            supplier_name="SAHAB OFFICE SUPPLIES",
            invoice_number="INV-2026-001",
            invoice_date="2026-11-15",
            customer_name="Oman AI Research Center",
            subtotal=41.00,
            vat_amount=2.05,
            total_amount=50.00,
        )
def test_incorrect_vat_amount_is_rejected():
    with pytest.raises(ValidationError):
        Invoice(
            supplier_name="SAHAB OFFICE SUPPLIES",
            invoice_number="INV-2026-002",
            invoice_date="2026-11-15",
            customer_name="Oman AI Research Center",
            subtotal=100.00,
            vat_amount=10.00,
            total_amount=110.00,
        )