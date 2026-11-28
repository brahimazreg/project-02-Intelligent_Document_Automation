import sys
from pathlib import Path

import pytest

import main as cli


def test_cli_with_custom_output_path(
    monkeypatch,
    tmp_path,
    capsys,
):
    """Test CLI processing with a custom output path."""

    input_file = tmp_path / "invoice.txt"
    output_file = tmp_path / "custom_invoice.json"

    invoice = object()
    calls = {}

    def fake_process_invoice(file_path, language="eng"):
        calls["file_path"] = file_path
        calls["language"] = language
        return invoice

    def fake_save_invoice(invoice_data, output_path):
        calls["invoice"] = invoice_data
        calls["output_path"] = output_path
        return output_path

    monkeypatch.setattr(
        cli,
        "process_invoice_document",
        fake_process_invoice,
    )

    monkeypatch.setattr(
        cli,
        "save_invoice_as_json",
        fake_save_invoice,
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "main.py",
            str(input_file),
            "--output",
            str(output_file),
            "--language",
            "fra",
        ],
    )

    cli.main()

    assert calls["file_path"] == input_file
    assert calls["language"] == "fra"
    assert calls["invoice"] is invoice
    assert calls["output_path"] == output_file

    captured = capsys.readouterr()

    assert "Invoice processed successfully." in captured.out
    assert str(output_file) in captured.out


def test_cli_uses_default_output_path(
    monkeypatch,
    tmp_path,
):
    """Test CLI processing with the default output path."""

    monkeypatch.chdir(tmp_path)

    input_file = Path("invoice.pdf")
    expected_output = (
        Path("data/processed/exports/invoice.json")
    )

    calls = {}

    monkeypatch.setattr(
        cli,
        "process_invoice_document",
        lambda file_path, language="eng": object(),
    )

    def fake_save_invoice(invoice_data, output_path):
        calls["output_path"] = output_path
        return output_path

    monkeypatch.setattr(
        cli,
        "save_invoice_as_json",
        fake_save_invoice,
    )

    monkeypatch.setattr(
        sys,
        "argv",
        ["main.py", str(input_file)],
    )

    cli.main()

    assert calls["output_path"] == expected_output


def test_cli_handles_missing_file(
    monkeypatch,
    capsys,
):
    """Test CLI error handling for a missing document."""

    def fake_process_invoice(file_path, language="eng"):
        raise FileNotFoundError("Document not found.")

    monkeypatch.setattr(
        cli,
        "process_invoice_document",
        fake_process_invoice,
    )

    monkeypatch.setattr(
        sys,
        "argv",
        ["main.py", "missing_invoice.pdf"],
    )

    with pytest.raises(SystemExit) as error:
        cli.main()

    assert error.value.code == 1

    captured = capsys.readouterr()

    assert "Error: Document not found." in captured.err