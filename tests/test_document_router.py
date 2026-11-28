import pytest

from src.extraction import document_router


def test_routes_pdf_to_pdf_extractor(tmp_path, monkeypatch):
    pdf_path = tmp_path / "invoice.pdf"
    pdf_path.touch()

    called = {}

    def fake_extract_text_from_pdf(file_path, language="eng"):
        called["file_path"] = file_path
        called["language"] = language
        return "PDF text"

    monkeypatch.setattr(
        document_router,
        "extract_text_from_pdf",
        fake_extract_text_from_pdf,
    )

    result = document_router.extract_text_from_document(
        pdf_path,
        language="fra",
    )

    assert result == "PDF text"
    assert called["file_path"] == pdf_path
    assert called["language"] == "fra"


@pytest.mark.parametrize(
    "extension",
    [".png", ".jpg", ".jpeg"],
)
def test_routes_image_formats_to_image_extractor(
    tmp_path,
    monkeypatch,
    extension,
):
    image_path = tmp_path / f"invoice{extension}"
    image_path.touch()

    called = {}

    def fake_extract_text_from_image(file_path, language="eng"):
        called["file_path"] = file_path
        called["language"] = language
        return "Image text"

    monkeypatch.setattr(
        document_router,
        "extract_text_from_image",
        fake_extract_text_from_image,
    )

    result = document_router.extract_text_from_document(
        image_path,
        language="ara",
    )

    assert result == "Image text"
    assert called["file_path"] == image_path
    assert called["language"] == "ara"


def test_routes_txt_to_txt_extractor(tmp_path, monkeypatch):
    txt_path = tmp_path / "invoice.txt"
    txt_path.touch()

    monkeypatch.setattr(
        document_router,
        "extract_text_from_txt",
        lambda file_path: "TXT text",
    )

    result = document_router.extract_text_from_document(txt_path)

    assert result == "TXT text"


def test_routes_docx_to_docx_extractor(tmp_path, monkeypatch):
    docx_path = tmp_path / "invoice.docx"
    docx_path.touch()

    monkeypatch.setattr(
        document_router,
        "extract_text_from_docx",
        lambda file_path: "DOCX text",
    )

    result = document_router.extract_text_from_document(docx_path)

    assert result == "DOCX text"


def test_raises_error_when_file_does_not_exist(tmp_path):
    missing_path = tmp_path / "missing.pdf"

    with pytest.raises(FileNotFoundError):
        document_router.extract_text_from_document(missing_path)


def test_raises_error_for_unsupported_format(tmp_path):
    unsupported_path = tmp_path / "invoice.xlsx"
    unsupported_path.touch()

    with pytest.raises(ValueError, match="Unsupported document format"):
        document_router.extract_text_from_document(unsupported_path)