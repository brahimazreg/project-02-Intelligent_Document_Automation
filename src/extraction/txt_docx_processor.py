from pathlib import Path
from docx import Document


def extract_text_from_txt(
    file_path: str | Path,
) -> str:
    """
    Extract text from a TXT document.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Text file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".txt":
        raise ValueError(
            "The provided file is not a TXT document."
        )

    return file_path.read_text(
        encoding="utf-8"
    ).strip()


def extract_text_from_docx(
    file_path: str | Path,
) -> str:
    """
    Extract text from a DOCX document.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"DOCX file not found: {file_path}"
        )

    if file_path.suffix.lower() != ".docx":
        raise ValueError(
            "The provided file is not a DOCX document."
        )

    document = Document(file_path)

    extracted_content = []

    # Extract text from paragraphs
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_content.append(paragraph.text.strip())

    # Extract text from tables
    for table in document.tables:
        for row in table.rows:
            row_text = [
                cell.text.strip()
                for cell in row.cells
                if cell.text.strip()
            ]

            if row_text:
                extracted_content.append(
                    " | ".join(row_text)
                )

    return "\n".join(extracted_content).strip()