# Intelligent Document Automation

An automated invoice-processing application that extracts structured information from documents, validates invoice data, and exports results as JSON.

## Project Overview

This project automates the processing of invoice documents in multiple formats. It combines document extraction, Optical Character Recognition (OCR), information extraction, data validation, and structured JSON export.

The application currently provides two interfaces:
- A command-line interface (CLI).
- A Streamlit web interface.

## Features

- **Multiple document formats:** PDF, PNG, JPG, JPEG, TXT, and DOCX.
- **OCR processing:** Tesseract OCR 5.5.3 with English, French, and Arabic language support.
- **Document routing:** Selects the appropriate processing method based on document format.
- **Invoice information extraction:** Extracts invoice fields using regular expressions.
- **Data validation:** Uses Pydantic v2 to validate invoice fields and financial calculations.
- **JSON export:** Converts extracted invoice information into structured JSON.
- **User interface:** Streamlit application for uploading and processing invoices.
- **Automated testing:** Pytest test suite covering the main processing components.

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| uv | Python environment and dependency management |
| Tesseract OCR | Optical Character Recognition |
| PyMuPDF | PDF processing |
| Pillow | Image processing |
| Pytesseract | Python integration with Tesseract |
| python-docx | DOCX processing |
| Pydantic v2 | Data models and validation |
| Streamlit | Web interface |
| Pytest | Automated testing |

## Project Structure

```text
project-02-Intelligent_Document_Automation/
│
├── data/
│   ├── raw/
│   │   └── samples/
│   └── processed/
│       └── exports/
│
├── src/
│   ├── config/
│   ├── export/
│   ├── extraction/
│   ├── ocr/
│   ├── reporting/
│   └── validation/
│
├── tests/
├── app.py
├── main.py
├── dockerfile
├── .dockerignore
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── progress.md
```

## Installation

### Prerequisites

- Python 3.11
- [uv](https://docs.astral.sh/uv/)
- Tesseract OCR 5.5.3 or a compatible installed version

Tesseract must be installed separately from the Python dependencies. The English, French, and Arabic language data should also be available.

### Set up the environment

Clone the repository:

```bash
git clone https://github.com/brahimazreg/project-02-Intelligent_Document_Automation.git
cd project-02-Intelligent_Document_Automation
```

Install project dependencies:

```bash
uv sync
```

## Running the Application

### Streamlit interface

```bash
uv run streamlit run app.py
```

### Command-line interface

The CLI entry point is:

```bash
uv run python main.py
```

## Running Tests

Run the complete test suite:

```bash
uv run pytest tests/ -v
```

**Latest verified result:** 41 tests passed.

## Invoice Validation

The invoice schema uses Pydantic v2 and includes:

- Required field validation.
- Data type validation.
- Non-negative monetary amounts.
- Subtotal plus VAT must equal the total amount, with a tolerance of 0.01 OMR.
- VAT must equal 5% of the subtotal, with a tolerance of 0.01 OMR.

Monetary values currently use Python `float`.

## Sample Documents

The `data/raw/samples/` directory contains synthetic invoice examples in supported document formats. These examples are intended for testing and demonstration.

## Current Status

The Streamlit application, CLI, document-processing pipeline, invoice extraction, validation, and JSON export have been implemented.

Future development includes:
- FastAPI backend.
- Docker-based API deployment.
- Cloud deployment.
- Additional project documentation.

## Author

**Brahim Azreg**

Project 2 — Intelligent Document Automation

AI Portfolio Project
