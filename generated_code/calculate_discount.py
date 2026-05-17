"""discount_calculator.py

A small, production‑ready module that calculates the final price of a product
after applying a percentage discount and then adding tax.

The public API consists of a single function:

    calculate_final_price(original_price, discount_percent, tax_percent)

The function returns a dictionary with the following keys:

* ``final_price`` – price after discount and tax
* ``discount_amount`` – monetary value of the discount
* ``tax_amount`` – monetary value of the tax applied to the discounted price

All inputs are validated and meaningful ``ValueError`` exceptions are raised
for invalid data.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Mapping


class DiscountCalculationError(ValueError):
    """Base class for errors raised by ``discount_calculator``."""

    pass


def _validate_percentage(name: str, value: float) -> None:
    """Validate that *value* is a percentage between 0 and 100 inclusive.

    Args:
        name: Human readable name used in the exception message.
        value: The numeric value to validate.

    Raises:
        DiscountCalculationError: If *value* is not a number or is outside the
            allowed range.
    """
    if not isinstance(value, (int, float)):
        raise DiscountCalculationError(f"{name} must be a number, got {type(value)}")
    if not (0 <= value <= 100):
        raise DiscountCalculationError(
            f"{name} must be between 0 and 100 inclusive, got {value}"
        )


def _validate_price(value: float) -> None:
    """Validate that *value* is a non‑negative price.

    Args:
        value: The price to validate.

    Raises:
        DiscountCalculationError: If *value* is not a number or is negative.
    """
    if not isinstance(value, (int, float)):
        raise DiscountCalculationError(f"original_price must be a number, got {type(value)}")
    if value < 0:
        raise DiscountCalculationError(f"original_price cannot be negative, got {value}")


def calculate_final_price(
    original_price: float,
    discount_percent: float,
    tax_percent: float,
) -> Dict[str, float]:
    """Calculate the final price after discount and tax.

    The calculation follows these steps:

    1. Compute the discount amount: ``original_price * discount_percent / 100``.
    2. Subtract the discount amount from the original price.
    3. Compute the tax amount on the discounted price:
       ``discounted_price * tax_percent / 100``.
    4. Add the tax amount to obtain the final price.

    Args:
        original_price: The initial price before any discounts.
        discount_percent: Discount expressed as a percentage (0‑100).
        tax_percent: Tax expressed as a percentage (0‑100).

    Returns:
        A dictionary with keys ``final_price``, ``discount_amount`` and
        ``tax_amount``. All monetary values are rounded to two decimal places.

    Raises:
        DiscountCalculationError: If any input fails validation.
    """
    _validate_price(original_price)
    _validate_percentage("discount_percent", discount_percent)
    _validate_percentage("tax_percent", tax_percent)

    discount_amount = round(original_price * discount_percent / 100, 2)
    discounted_price = original_price - discount_amount
    tax_amount = round(discounted_price * tax_percent / 100, 2)
    final_price = round(discounted_price + tax_amount, 2)

    return {
        "final_price": final_price,
        "discount_amount": discount_amount,
        "tax_amount": tax_amount,
    }


# --------------------------------------------------------------------------- #
# Optional convenience: a simple data class for clearer return typing
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class DiscountResult:
    """Typed representation of the calculation result.

    Attributes:
        final_price: Price after applying discount and tax.
        discount_amount: Monetary discount applied.
        tax_amount: Tax applied to the discounted price.
    """

    final_price: float
    discount_amount: float
    tax_amount: float

    @classmethod
    def from_mapping(cls, mapping: Mapping[str, float]) -> "DiscountResult":
        """Create a :class:`DiscountResult` from a mapping.

        This is useful when the result originates from ``calculate_final_price``.
        """
        return cls(
            final_price=mapping["final_price"],
            discount_amount=mapping["discount_amount"],
            tax_amount=mapping["tax_amount"],
        )


def calculate_final_price_typed(
    original_price: float,
    discount_percent: float,
    tax_percent: float,
) -> DiscountResult:
    """Typed wrapper around :func:`calculate_final_price`.

    Returns a :class:`DiscountResult` instance instead of a plain ``dict``.
    """
    result_dict = calculate_final_price(original_price, discount_percent, tax_percent)
    return DiscountResult.from_mapping(result_dict)


# --------------------------------------------------------------------------- #
# Simple manual test when the module is executed directly
# --------------------------------------------------------------------------- #


if __name__ == "__main__":
    # Example input matching the test scenario
    example_input = {
        "original_price": 100,
        "discount_percent": 20,
        "tax_percent": 10,
    }

    try:
        result = calculate_final_price(**example_input)
        print("Calculation result:", result)
    except DiscountCalculationError as exc:
        print("Error:", exc)