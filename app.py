import json
import os
import streamlit as st
import requests

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000",
)

# Configure the Streamlit page
st.set_page_config(
    page_title="Intelligent Document Automation",
    page_icon="📄",
    layout="centered",
)



# Application heading
st.title("📄 Intelligent Document Automation")

st.write(
    "Upload an invoice to extract, validate, "
    "and export structured invoice information."
)

# Document upload section
st.header("Upload Invoice")

uploaded_file = st.file_uploader(
    "Choose an invoice document",
    type=["pdf", "png", "jpg", "jpeg", "txt", "docx"],
    help="Supported formats: PDF, PNG, JPG, JPEG, TXT and DOCX. Maximum size: 10 MB.",
)

if uploaded_file is not None:
    file_size_mb = uploaded_file.size / (1024 * 1024)

    if file_size_mb > 10:
        st.error("File size exceeds the 10 MB limit.")
    else:
        st.success(f"Uploaded successfully: {uploaded_file.name}")
        st.write(f"File size: {file_size_mb:.2f} MB")

    
# OCR language selection
st.header("OCR Settings")

language_options = {
    "English": "eng",
    "French": "fra",
    "Arabic": "ara",
}

selected_language = st.selectbox(
    "Select OCR language",
    options=list(language_options.keys()),
    index=0,
)

language_code = language_options[selected_language]


# Invoice processing section
st.header("Process Invoice")

if uploaded_file is not None and file_size_mb <= 10:

    if st.button("Process Invoice", type="primary"):
        try:
            with st.spinner("Processing invoice..."):

                response = requests.post(
                    f"{API_URL}/process-invoice",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type or "application/octet-stream",
                        )
                    },
                    params={"language": language_code},
                    timeout=120,
                )

                response.raise_for_status()

                invoice = response.json()

            st.session_state["invoice"] = invoice

            st.success("Invoice processed and validated successfully!")

        except requests.HTTPError:
            try:
                error_detail = response.json().get(
                    "detail",
                    "Invoice processing failed."
                )
            except ValueError:
                error_detail = "The API returned an invalid response."

            st.error(error_detail)

        except requests.RequestException as error:
            st.error(f"Could not connect to the API: {error}")


# Invoice results section
if "invoice" in st.session_state:

    invoice = st.session_state["invoice"]

    st.header("Extracted Invoice Information")

    # Display extracted invoice fields
    st.json(invoice)

    # Generate formatted JSON for download
    json_data = json.dumps(invoice, indent=4, ensure_ascii=False)

    st.download_button(
        label="Download Invoice JSON",
        data=json_data,
        file_name=f"invoice_{invoice.get('invoice_number', 'unknown')}.json",
        mime="application/json",
        type="primary",
    )