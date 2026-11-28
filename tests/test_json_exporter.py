import json
from datetime import date

from src.export.json_exporter import save_invoice_as_json
from src.extraction.invoice_schema import Invoice


def test_save_invoice_as_json(tmp_path):
    """Test saving a validated invoice as a JSON file."""

    invoice = Invoice(
        supplier_name="SAHAB OFFICE SUPPLIES",
        invoice_number="INV-2026-001",
        invoice_date=date(2026, 11, 15),
        customer_name="Oman AI Research Center",
        subtotal=41.00,
        vat_amount=2.05,
        total_amount=43.05,
        currency="OMR",
    )

    output_path = tmp_path / "exports" / "invoice.json"

    result = save_invoice_as_json(
        invoice,
        output_path,
    )

    assert result == output_path
    assert output_path.exists()

    # Read the saved JSON file
    saved_data = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert saved_data["supplier_name"] == "SAHAB OFFICE SUPPLIES"
    assert saved_data["invoice_number"] == "INV-2026-001"
    assert saved_data["invoice_date"] == "2026-11-15"
    assert saved_data["total_amount"] == 43.05
    assert saved_data["currency"] == "OMR"