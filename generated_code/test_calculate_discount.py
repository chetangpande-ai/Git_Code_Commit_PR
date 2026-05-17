"""pytest test suite for the discount calculator.

The function under test is expected to have the following signature:

    calculate_discount(original_price: float,
                       discount_percent: float,
                       tax_percent: float) -> dict

and return a dictionary with the keys:
    - "final_price"
    - "discount_amount"
    - "tax_amount"
"""

import pytest

# Import the function to be tested. Adjust the import path according to your project layout.
# For example, if the implementation lives in `myapp/discount.py`, you would write:
# from myapp.discount import calculate_discount
from discount import calculate_discount


@pytest.fixture
def calculator():
    """Fixture that provides the discount calculation function."""
    return calculate_discount


# ---------------------------------------------------------------------------
# Normal scenarios
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "original, discount_pct, tax_pct, expected",
    [
        # Provided example
        (
            100,
            20,
            10,
            {"final_price": 88.0, "discount_amount": 20, "tax_amount": 8},
        ),
        # No discount, only tax
        (
            200,
            0,
            15,
            {"final_price": 230.0, "discount_amount": 0, "tax_amount": 30},
        ),
        # No tax, only discount
        (
            150,
            10,
            0,
            {"final_price": 135.0, "discount_amount": 15, "tax_amount": 0},
        ),
        # Both discount and tax are zero
        (
            50,
            0,
            0,
            {"final_price": 50.0, "discount_amount": 0, "tax_amount": 0},
        ),
        # 100 % discount – final price should be zero regardless of tax
        (
            80,
            100,
            12,
            {"final_price": 0.0, "discount_amount": 80, "tax_amount": 0},
        ),
        # Large numbers with decimals
        (
            1_000_000.75,
            12.5,
            8.75,
            {
                "final_price": 950_000.66,
                "discount_amount": 125_000.09,
                "tax_amount": 82.81,
            },
        ),
    ],
)
def test_calculate_discount_normal_cases(
    calculator, original, discount_pct, tax_pct, expected
):
    """Verify that the calculator returns the correct breakdown for typical inputs."""
    result = calculator(original, discount_pct, tax_pct)

    # Use pytest.approx for floating‑point tolerance
    assert result["final_price"] == pytest.approx(expected["final_price"])
    assert result["discount_amount"] == pytest.approx(expected["discount_amount"])
    assert result["tax_amount"] == pytest.approx(expected["tax_amount"])


# ---------------------------------------------------------------------------
# Edge cases – invalid inputs
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "original, discount_pct, tax_pct, exc_type",
    [
        # Negative original price
        (-10, 10, 5, ValueError),
        # Negative discount percent
        (100, -5, 5, ValueError),
        # Negative tax percent
        (100, 5, -3, ValueError),
        # Discount greater than 100 %
        (100, 150, 10, ValueError),
        # Non‑numeric input (string instead of number)
        ("one hundred", 10, 5, TypeError),
    ],
)
def test_calculate_discount_invalid_inputs(
    calculator, original, discount_pct, tax_pct, exc_type
):
    """Ensure the function raises appropriate exceptions for invalid arguments."""
    with pytest.raises(exc_type):
        calculator(original, discount_pct, tax_pct)


# ---------------------------------------------------------------------------
# Additional edge cases – rounding behaviour
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "original, discount_pct, tax_pct, expected_final",
    [
        # Values that produce a repeating decimal – check rounding to 2 decimal places
        (123.45, 33.33, 7.77, 84.61),
        # Very small numbers
        (0.01, 50, 5, 0.00525),
    ],
)
def test_calculate_discount_rounding(calculator, original, discount_pct, tax_pct, expected_final):
    """Check that the calculator handles rounding consistently."""
    result = calculator(original, discount_pct, tax_pct)

    # The implementation may round to two decimal places; we allow a small tolerance.
    assert result["final_price"] == pytest.approx(expected_final, rel=1e-4)