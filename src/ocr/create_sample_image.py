from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define input and output files
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "samples" / "sample_invoice.txt"
OUTPUT_FILE = PROJECT_ROOT / "data" / "raw" / "samples" / "sample_invoice.png"

# Read the invoice text
invoice_text = INPUT_FILE.read_text(encoding="utf-8")

# Load a readable font
font_path = Path("C:/Windows/Fonts/arial.ttf")

if font_path.exists():
    font = ImageFont.truetype(str(font_path), size=30)
else:
    font = ImageFont.load_default()

# Calculate the image height based on the text
lines = invoice_text.splitlines()
line_height = 48
margin = 60

image_height = (len(lines) * line_height) + (margin * 2)

# Create a white image
image = Image.new("RGB", (1400, image_height), color="white")
draw = ImageDraw.Draw(image)

# Write the invoice onto the image
draw.multiline_text(
    (margin, margin),
    invoice_text,
    fill="black",
    font=font,
    spacing=12,
)

# Save the image
image.save(OUTPUT_FILE)

print(f"Image created successfully: {OUTPUT_FILE}")
print(f"Image dimensions: {image.width} x {image.height}")