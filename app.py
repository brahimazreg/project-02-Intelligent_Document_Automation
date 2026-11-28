import tempfile
from pathlib import Path
import streamlit as st

from src.extraction.invoice_pipeline import process_invoice_document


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
            # Preserve the uploaded file extension
            file_extension = Path(uploaded_file.name).suffix.lower()

            # Save upload temporarily for the existing pipeline
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=file_extension,
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                temp_file_path = Path(temp_file.name)

            # Process invoice using the existing pipeline
            with st.spinner("Processing invoice..."):

                invoice = process_invoice_document(
                    temp_file_path,
                    language=language_code,
                )

            st.session_state["invoice"] = invoice

            st.success("Invoice processed and validated successfully!")

        except Exception as error:
            st.error(f"Invoice processing failed: {error}")

        finally:
            if "temp_file_path" in locals():
                temp_file_path.unlink(missing_ok=True)


# Invoice results section
if "invoice" in st.session_state:

    invoice = st.session_state["invoice"]

    st.header("Extracted Invoice Information")

    # Display validated invoice fields
    st.json(invoice.model_dump(mode="json"))

    # Generate formatted JSON for download
    json_data = invoice.model_dump_json(indent=4)

    st.download_button(
        label="Download Invoice JSON",
        data=json_data,
        file_name=f"invoice_{invoice.invoice_number}.json",
        mime="application/json",
        type="primary",
    )


