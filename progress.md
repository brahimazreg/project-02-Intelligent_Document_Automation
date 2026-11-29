# Project 2 — Intelligent Document Automation
## Progress Report — 28 November 2026

### 1. Completed work

**Invoice processing pipeline**
- PDF, PNG, JPG, JPEG, TXT and DOCX support.
- OCR integration using Tesseract.
- English, French and Arabic OCR languages.
- Invoice information extraction.
- Pydantic invoice validation.
- VAT validation at 5%.
- Subtotal + VAT = total validation.
- Streamlit interface with invoice upload, language selection and JSON download.

**FastAPI backend**
- `GET /` health endpoint.
- `POST /process-invoice` endpoint.
- Supported file extension validation.
- OCR language validation.
- 10 MB upload size limit.
- Empty file rejection (HTTP 400).
- Oversized file rejection (HTTP 413).
- Processing errors handled with HTTP 422.
- Detailed server-side error logging.
- Temporary-file cleanup.

**Testing**
- Full existing test suite: 41/41 tests passed.
- Successful invoice processing tested.
- Incorrect VAT and invoice totals tested.
- Unsupported file format tested.
- Empty upload tested.
- Oversized upload tested.
- Error logging and generic API error response tested.

### 2. Deployment preparation

Target platform: Render.

Planned architecture:
- FastAPI backend service.
- Streamlit frontend service.
- Streamlit communicates with FastAPI through HTTP requests.

Existing deployment files:
- `dockerfile`
- `pyproject.toml`
- `uv.lock`
- `.dockerignore`

Dockerfile already installs:
- Tesseract OCR.
- English language data.
- French language data.
- Arabic language data.

### 3. Current unfinished work — IMPORTANT

We started separating Streamlit from FastAPI so that they can be deployed as two independent Render services.

Previously, `app.py` called the invoice processing pipeline directly:

`process_invoice_document(...)`

We started changing it to send HTTP requests to FastAPI using the `requests` library.

The following changes were discussed:

- Add `import requests` to `app.py`.
- Configure `API_URL` using Streamlit secrets, with local default `http://127.0.0.1:8000`.
- Replace the direct processing call with `requests.post()` to `/process-invoice`.
- Update the results display because FastAPI returns a JSON dictionary rather than a Pydantic object.

**IMPORTANT: The frontend/backend integration is NOT yet verified.**

### 4. Issue identified in `src/api/main.py`

The code pasted during the last session contained mistakes:

1. Streamlit configuration (`st.secrets`) was accidentally placed in the FastAPI file.
2. `import requests` was also placed in the wrong file.
3. The upload-reading loop had incorrect indentation.
4. The file-writing statement was outside the first loop.
5. Two upload-reading loops were present.

The proposed corrections were given, but the user has NOT yet confirmed applying them.

### 5. First tasks for the next session

1. Correct the imports in `src/api/main.py`.
2. Remove the `API_URL` and `requests` code from the FastAPI file.
3. Correct the chunk-reading loop so every chunk is written to the temporary file.
4. Run:
   `python -m py_compile src/api/main.py`
5. Verify the backend still works.
6. Inspect and verify `app.py`.
7. Update the Streamlit results section to handle JSON dictionaries.
8. Test Streamlit-to-FastAPI communication locally.
9. Finalize Docker configuration.
10. Push to GitHub and deploy the FastAPI and Streamlit services separately on Render.

### 6. Working method

Continue step by step:
- Explain each change.
- Make one change at a time.
- Ask the user to run commands and share output.
- Do not rewrite working code unnecessarily.
- Verify locally before deployment.

**Current status:** Core application and API functionality are working and tested. Render deployment preparation and frontend/backend separation are in progress.