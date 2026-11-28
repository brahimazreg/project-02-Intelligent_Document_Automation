# Project 2 — Intelligent Document Automation
## Progress Report — 27 November 2026

### 1. Current project status

The Streamlit application is functional. The main invoice-processing pipeline works, and the project has automated tests covering document extraction, OCR, validation, JSON export, and CLI functionality.

We are currently improving the invoice validation rules.

### 2. Completed work

- Python 3.11 environment configured using `uv`.
- Tesseract OCR 5.5.3 installed and configured.
- OCR languages available: English, French, Arabic.
- PDF processing implemented (digital PDFs and scanned PDFs).
- Image processing implemented (PNG, JPG, JPEG).
- TXT and DOCX processing implemented.
- Document router implemented.
- Invoice information extraction implemented using regular expressions.
- Invoice schema implemented using Pydantic v2.
- Invoice pipeline implemented.
- JSON export implemented.
- CLI implemented.
- Streamlit interface implemented and tested.
- Invoice schema validation includes:
  - Required fields.
  - Correct data types.
  - Non-negative monetary amounts.
  - Cross-field validation: subtotal + VAT = total amount (0.01 OMR tolerance).
  - Standard VAT validation: VAT = 5% of subtotal (0.01 OMR tolerance).

### 3. Latest technical changes

File modified:
`src/extraction/invoice_schema.py`

The existing `validate_total()` model validator now checks:

1. VAT corresponds to 5% of the subtotal.
2. Subtotal + VAT matches the total amount.

Pydantic version: 2.14.4.

Decision: Keep `float` for monetary values for now. Do not migrate to `Decimal` yet.

### 4. Latest test results

Invoice schema tests:

`python -m pytest tests/test_invoice_schema.py -v`

Result: **5 passed**.

Full test suite:

`python -m pytest tests/ -v`

Result: **40 passed, 1 failed**.

The failure is:

`tests/test_invoice_pipeline.py::test_process_invoice_from_other_formats[data/raw/samples/sample_invoice.docx-Oman AI Research Center-453.05]`

### 5. Current problem — IMPORTANT CHECKPOINT

The new 5% VAT validation correctly detected an inconsistency in the existing DOCX sample invoice.

File:
`data/raw/samples/sample_invoice.docx`

Extracted document content:

- Subtotal: 410.00 OMR
- VAT Amount: 43.05 OMR
- Total Amount: 453.05 OMR

These figures are inconsistent with the standard 5% VAT rule.

Correct figures should be:

- Subtotal: 410.00 OMR
- VAT Amount: 20.50 OMR
- Total Amount: 430.50 OMR

The extraction command was run successfully:

`python -c "from src.extraction.document_router import extract_text_from_document; print(extract_text_from_document('data/raw/samples/sample_invoice.docx'))"`

### 6. EXACT POINT TO RESUME

We stopped immediately before correcting the DOCX sample invoice.

First task tomorrow:

1. Open `data/raw/samples/sample_invoice.docx` in Microsoft Word.
2. Change:
   - `VAT Amount: 43.05 OMR` to `VAT Amount: 20.50 OMR`
   - `Total Amount: 453.05 OMR` to `Total Amount: 430.50 OMR`
   - `VAT | 43.05 OMR` to `VAT | 20.50 OMR`
3. Save the document.
4. Re-run the DOCX text extraction command to verify the changes.
5. Update the expected total in `tests/test_invoice_pipeline.py` from `453.05` to `430.50` for the DOCX test case.
6. Run the DOCX-specific test.
7. Run the complete test suite and verify that all tests pass.

Do not weaken or remove the VAT validation rule to make the test pass.

### 7. Learning preferences and instructions for the next session

- Teach me step by step.
- Explain the purpose of each code change.
- Make only one change at a time.
- Ask me to run commands and share their output before proceeding.
- Do not rewrite working code unnecessarily.
- I want to understand the implementation deeply enough to defend this project in my AI program in Oman.
- Communicate in English only.

**Resume exactly at section 6: Correcting the DOCX sample invoice.**

I recommend preserving this checkpoint in your project notes:
- Corrected data/raw/samples/sample_invoice.docx.
- Updated the DOCX expected total in test_invoice_pipeline.py.
- Updated the outdated VAT assertion in test_txt_docx_processor.py.
- Confirmed the DOCX-specific pipeline test passes.
- Confirmed the complete suite passes: 41/41.

