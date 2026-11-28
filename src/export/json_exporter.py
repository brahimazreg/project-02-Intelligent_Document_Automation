from pathlib import Path

from src.extraction.invoice_schema import Invoice


def save_invoice_as_json(
    invoice: Invoice,
    output_path: str | Path,
) -> Path:
    """
    Save a validated invoice as a JSON file.

    Args:
        invoice: Validated Invoice object.
        output_path: Destination path for the JSON file.

    Returns:
        Path to the saved JSON file.
    """

    output_path = Path(output_path)

    # Create the destination directory if necessary
    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # Convert the Pydantic model into formatted JSON
    json_content = invoice.model_dump_json(indent=4)

    # Save the JSON content to a file
    output_path.write_text(
        json_content,
        encoding="utf-8",
    )
    
    return output_path