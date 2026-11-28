import argparse
from pathlib import Path

from pydantic import ValidationError

from src.extraction.invoice_pipeline import process_invoice_document
from src.export.json_exporter import save_invoice_as_json


def main() -> None:
    """
    Command-line entry point for invoice processing.
    """

    parser = argparse.ArgumentParser(
        description="Extract, validate and export invoice documents."
    )

    parser.add_argument(
        "input_file",
        type=Path,
        help="Path to the invoice document.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional path for the output JSON file.",
    )

    parser.add_argument(
        "--language",
        choices=["eng", "fra", "ara"],
        default="eng",
        help="OCR language (default: eng).",
    )

    args = parser.parse_args()

    try:
        # Process and validate the invoice
        invoice = process_invoice_document(
            args.input_file,
            language=args.language,
        )

        # Determine the JSON output location
        output_path = args.output

        if output_path is None:
            output_path = (
                Path("data/processed/exports")
                / f"{args.input_file.stem}.json"
            )

        # Export the validated invoice
        saved_path = save_invoice_as_json(
            invoice,
            output_path,
        )

        print("Invoice processed successfully.")
        print(f"JSON file saved to: {saved_path}")

    except (FileNotFoundError, ValueError, OSError, ValidationError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()