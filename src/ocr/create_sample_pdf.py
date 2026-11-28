from pathlib import Path

from PIL import Image


PROJECT_ROOT = Path(__file__).resolve().parents[2]

IMAGE_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.png"
)

PDF_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "samples"
    / "sample_invoice.pdf"
)

# Open the invoice image
image = Image.open(IMAGE_PATH).convert("RGB")

# Convert the image into a PDF
image.save(PDF_PATH, "PDF", resolution=150.0)

print(f"PDF created successfully: {PDF_PATH}")