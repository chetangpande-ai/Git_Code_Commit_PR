"""
Pytest suite for the email validator.

The validator is expected to be a callable `validate_email(email: str) -> dict`
that returns a dictionary with a single key ``is_valid`` indicating whether the
provided e‑mail address conforms to a standard format.
"""

import pytest

# Import the function under test. Adjust the import path to match your project layout.
# For example, if the implementation lives in `myapp/validation.py`, use:
# from myapp.validation import validate_email
from email_validator import validate_email


@pytest.fixture(scope="module")
def validator():
    """Fixture that provides the email validation function."""
    return validate_email


# -------------------------------------------------------------------------
# Normal and edge‑case parametrized tests
# -------------------------------------------------------------------------
@pytest.mark.parametrize(
    "email, expected_is_valid",
    [
        # ---- Valid, typical addresses ---------------------------------------
        ("test@example.com", True),
        ("user.name+tag+sorting@example.com", True),
        ("user_name@example.co.uk", True),
        ("user-name@sub.example.com", True),
        ("firstname.lastname@domain.com", True),
        ("email@123.123.123.123", True),          # IP address domain (allowed by many validators)
        ("email@[123.123.123.123]", True),        # Bracketed IP address

        # ---- Unicode / Internationalized Email Addresses --------------------
        ("用户@例子.公司.cn", True),               # Chinese characters (IDN)

        # ---- Invalid / malformed addresses ---------------------------------
        ("plainaddress", False),                  # missing '@'
        ("@no-local-part.com", False),            # missing local part
        ("Outlook Contact <outlook-contact@domain.com>", False),  # name + address
        ("user@.invalid.com", False),             # domain starts with a dot
        ("user@invalid..com", False),             # double dot in domain
        ("user@@example.com", False),             # double '@'
        ("user@example", False),                  # missing top‑level domain
        ("user@localhost", False),                # localhost without a dot
        ("", False),                              # empty string
        ("   ", False),                           # whitespace only
        (".user@example.com", False),             # leading dot in local part
        ("user.@example.com", False),             # trailing dot in local part
        ("user..name@example.com", False),        # consecutive dots in local part
        ("verylonglocalpart" + "a" * 250 + "@example.com", False),  # overly long local part
        (None, False),                            # non‑string input (None)
        (12345, False),                           # non‑string input (int)
    ],
)
def test_validate_email_various_cases(validator, email, expected_is_valid):
    """
    Verify that the validator correctly identifies valid and invalid email
    addresses across a wide range of typical and edge‑case inputs.
    """
    result = validator(email)

    # The contract states the result must be a dict with an ``is_valid`` key.
    assert isinstance(result, dict), "Validator should return a dictionary"
    assert "is_valid" in result, "Result dictionary must contain the 'is_valid' key"

    # The boolean value must match the expectation.
    assert result["is_valid"] is expected_is_valid, (
        f"Validation result for '{email}' was {result['is_valid']}, "
        f"expected {expected_is_valid}"
    )


# -------------------------------------------------------------------------
# Additional tests for type safety and robustness
# -------------------------------------------------------------------------
@pytest.mark.parametrize(
    "invalid_input",
    [
        None,
        123,
        45.6,
        [],
        {},
        ("tuple",),
        b"bytes",
    ],
)
def test_validate_email_non_string_inputs(validator, invalid_input):
    """
    The validator should gracefully handle non‑string inputs by returning
    ``is_valid`` set to ``False`` rather than raising an exception.
    """
    result = validator(invalid_input)

    assert isinstance(result, dict), "Result should be a dictionary even for non‑string input"
    assert "is_valid" in result, "Result dictionary must contain the 'is_valid' key"
    assert result["is_valid"] is False, (
        f"Non‑string input {invalid_input!r} should be considered invalid"
    )