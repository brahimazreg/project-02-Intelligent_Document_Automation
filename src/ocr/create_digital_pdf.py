from pathlib import Path

import pymupdf

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.txt"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice_digital.pdf"
)

# Read the original invoice text
invoice_text = INPUT_FILE.read_text(encoding="utf-8")

# Create a new PDF
pdf = pymupdf.open()

# Add a page
page = pdf.new_page()

# Insert actual selectable text
page.insert_textbox(
    pymupdf.Rect(50, 50, 550, 750),
    invoice_text,
    fontsize=12,
    fontname="helv",
    lineheight=1.5,
)

# Save and close the PDF
pdf.save(OUTPUT_FILE)
pdf.close()

print(f"Digital PDF created successfully: {OUTPUT_FILE}")
