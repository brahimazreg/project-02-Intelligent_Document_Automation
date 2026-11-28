
from pathlib import Path

from docx import Document


# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the output location
OUTPUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.docx"
)


# Create a Word document
document = Document()

document.add_heading("INVOICE", level=1)

document.add_paragraph("Supplier: Oman AI Research Center")
document.add_paragraph("Invoice Number: INV-2026-001")
document.add_paragraph("Invoice Date: 2026-11-20")
document.add_paragraph("Customer: Oman Technology Solutions")

document.add_heading("Invoice Details", level=2)

# Create invoice table
table = document.add_table(rows=1, cols=2)

table.rows[0].cells[0].text = "Description"
table.rows[0].cells[1].text = "Amount"

row = table.add_row().cells
row[0].text = "AI Consulting Services"
row[1].text = "410.00 OMR"

row = table.add_row().cells
row[0].text = "VAT"
row[1].text = "43.05 OMR"

document.add_paragraph("Subtotal: 410.00 OMR")
document.add_paragraph("VAT Amount: 43.05 OMR")
document.add_paragraph("Total Amount: 453.05 OMR")
document.add_paragraph("Currency: OMR")


# Save the document
document.save(OUTPUT_PATH)

print(f"Sample DOCX created: {OUTPUT_PATH}")
