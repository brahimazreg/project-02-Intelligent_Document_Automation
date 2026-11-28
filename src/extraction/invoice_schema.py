from pydantic import BaseModel, Field, model_validator

from datetime import date
class Invoice(BaseModel):
    supplier_name: str

    invoice_number: str

    invoice_date: date

    customer_name: str

    subtotal: float = Field(ge=0)

    vat_amount: float = Field(ge=0)

    total_amount: float = Field(ge=0)

    currency: str = "OMR"

    @model_validator(mode="after")
    def validate_total(self):
        # Check that VAT is 5% of the subtotal
        expected_vat = self.subtotal * 0.05

        if abs(expected_vat - self.vat_amount) > 0.01:
            raise ValueError(
                "VAT amount does not match the standard 5% rate."
            )

        # Check that subtotal + VAT equals the total
        expected_total = self.subtotal + self.vat_amount

        if abs(expected_total - self.total_amount) > 0.01:
            raise ValueError(
                "Invoice total does not match subtotal + VAT."
            )

        return self