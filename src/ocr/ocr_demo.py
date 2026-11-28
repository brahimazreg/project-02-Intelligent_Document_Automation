from pathlib import Path

import pytesseract
from PIL import Image
from src.config.settings import configure_tesseract

# Configure Tesseract
configure_tesseract()

# Locate the sample invoice image
project_root = Path(__file__).resolve().parents[2]
image_path = project_root / "data" / "raw" / "samples" / "sample_invoice.png"

# Open the image
image = Image.open(image_path)

# Extract text using English OCR
extracted_text = pytesseract.image_to_string(image, lang="eng")

# Display the extracted text
print("OCR EXTRACTION RESULT")
print("=" * 40)
print(extracted_text)

# Save the extracted text
output_path = project_root / "data" / "processed" / "sample_invoice_ocr.txt"
output_path.write_text(extracted_text, encoding="utf-8")

print("\nOCR extraction completed.")
print(f"Extracted text saved to: {output_path}")