import re
from datetime import date, datetime
from src.extraction.invoice_schema import Invoice

def parse_invoice_date(date_text: str) -> date:
    """
    Convert an invoice date string into a Python date object.

    Supports multiple common date formats.
    """

    supported_formats = [
        "%d %B %Y",  # 15 November 2026
        "%Y-%m-%d",  # 2026-11-20
        "%d/%m/%Y",  # 15/11/2026
        "%d-%m-%Y",  # 15-11-2026
    ]

    for date_format in supported_formats:
        try:
            return datetime.strptime(
                date_text.strip(),
                date_format,
            ).date()

        except ValueError:
            continue

    raise ValueError(
        f"Unsupported invoice date format: {date_text}"
    )

def extract_field(pattern: str, text: str, field_name: str) -> str:
    """
    Extract a field using a regular expression.

    Raises:
        ValueError: If the field cannot be found.
    """

    match = re.search(pattern, text)

    if not match:
        raise ValueError(
            f"Could not extract required field: {field_name}"
        )

    return match.group(1).strip()

def extract_invoice_data(text: str) -> Invoice:
    """
    Extract structured information from raw invoice text.

    Args:
        text: Raw text extracted from an invoice.

    Returns:
        A validated Invoice object.
    """

    # Extract supplier name
    
    supplier_match = re.search(
            r"Supplier:\s*(.+)",
            text,
        )

    if supplier_match:
        supplier_name = supplier_match.group(1).strip()
    else:
        supplier_name = next(
            line.strip()
            for line in text.splitlines()
            if line.strip()
        )

    # Extract invoice information
    invoice_number = extract_field(
        r"Invoice Number:\s*(.+)",
        text,
        "invoice_number"
    )

    invoice_date_text = extract_field(
        r"Invoice Date:\s*(.+)",
        text,
        "invoice_date"
    )

    # Convert the extracted date into a Python date object
    invoice_date = parse_invoice_date(invoice_date_text)

    customer_name = extract_field(
        r"Customer:\s*(.+)",
        text,
        "customer_name"
    )

    subtotal = extract_field(
        r"Subtotal:\s*(\d+\.\d{2})",
        text,
        "subtotal"
    )

    vat_amount = extract_field(
        r"(?:VAT\s*\(5%\)|VAT Amount):\s*(\d+\.\d{2})",
        text,
        "vat_amount"
    )

    total_amount = extract_field(
        r"(?:TOTAL|Total Amount):\s*(\d+\.\d{2})",
        text,
        "total_amount"
    )

    currency = extract_field(
        r"(?:TOTAL:\s*\d+\.\d{2}\s+|Currency:\s*)([A-Z]{3})",
        text,
        "currency"
    )

    # Organize extracted information
    extracted_data = {
        "supplier_name": supplier_name,
        "invoice_number": invoice_number,
        "invoice_date": invoice_date,
        "customer_name": customer_name,
        "subtotal": subtotal,
        "vat_amount": vat_amount,
        "total_amount": total_amount,
        "currency": currency,
    }

    # Validate the extracted information using Pydantic
    return Invoice(**extracted_data)

