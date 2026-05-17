"""
Pytest suite for the ``validate_user_credentials`` function.

The function under test is expected to accept three arguments:
    - email (str): the user e‑mail address
    - password (str): the user password
    - min_password_length (int): minimum required length for the password

It should return a dictionary with the following keys:
    - "is_valid" (bool): ``True`` if both e‑mail and password meet the validation rules.
    - "error_message" (str | None): ``None`` when valid, otherwise a description of the first
      validation error encountered.
"""

import re
import pytest

# ----------------------------------------------------------------------
# Fixtures
# ----------------------------------------------------------------------
@pytest.fixture
def valid_email():
    """A well‑formed e‑mail address."""
    return "user@example.com"


@pytest.fixture
def valid_password():
    """A password that satisfies all validation rules."""
    return "SecurePass123!"


@pytest.fixture
def min_length():
    """The minimum password length required by the system."""
    return 8


# ----------------------------------------------------------------------
# Helper – a very small mock implementation (replace with the real import)
# ----------------------------------------------------------------------
# In a real test suite you would import the function from your code base, e.g.:
# from myapp.auth import validate_user_credentials
#
# For the purpose of this standalone example we provide a minimal implementation
# that mimics the expected behaviour.  Remove this block when testing the real code.
def validate_user_credentials(email: str, password: str, min_password_length: int):
    """Simple validator used only for demonstration purposes."""
    email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_regex, email):
        return {"is_valid": False, "error_message": "Invalid e‑mail format"}

    if len(password) < min_password_length:
        return {"is_valid": False, "error_message": "Password too short"}

    # Require at least one uppercase, one lowercase, one digit and one special char
    if not re.search(r"[A-Z]", password):
        return {"is_valid": False, "error_message": "Password must contain an uppercase letter"}
    if not re.search(r"[a-z]", password):
        return {"is_valid": False, "error_message": "Password must contain a lowercase letter"}
    if not re.search(r"\d", password):
        return {"is_valid": False, "error_message": "Password must contain a digit"}
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return {"is_valid": False, "error_message": "Password must contain a special character"}

    return {"is_valid": True, "error_message": None}


# ----------------------------------------------------------------------
# Test cases
# ----------------------------------------------------------------------
def test_valid_credentials(valid_email, valid_password, min_length):
    """
    Happy‑path test: a correctly formatted e‑mail and a strong password
    should be accepted.
    """
    result = validate_user_credentials(valid_email, valid_password, min_length)
    assert result == {"is_valid": True, "error_message": None}


@pytest.mark.parametrize(
    "email, expected_message",
    [
        ("plainaddress", "Invalid e‑mail format"),
        ("@missingusername.com", "Invalid e‑mail format"),
        ("user@.com.my", "Invalid e‑mail format"),
        ("user.name@example.", "Invalid e‑mail format"),
        ("user.name@.example.com", "Invalid e‑mail format"),
        ("user@@example.com", "Invalid e‑mail format"),
        ("user@example..com", "Invalid e‑mail format"),
    ],
)
def test_invalid_email_formats(email, expected_message, valid_password, min_length):
    """
    Parameterised test that checks a variety of malformed e‑mail addresses.
    The function should reject each one and return the appropriate error message.
    """
    result = validate_user_credentials(email, valid_password, min_length)
    assert result["is_valid"] is False
    assert result["error_message"] == expected_message


@pytest.mark.parametrize(
    "password, expected_message",
    [
        ("Short1!", "Password too short"),                     # length < min_length
        ("alllowercase123!", "Password must contain an uppercase letter"),
        ("ALLUPPERCASE123!", "Password must contain a lowercase letter"),
        ("NoDigits!", "Password must contain a digit"),
        ("NoSpecial123", "Password must contain a special character"),
        ("", "Password too short"),
    ],
)
def test_invalid_passwords(password, expected_message, valid_email, min_length):
    """
    Parameterised test covering password‑specific validation failures.
    """
    result = validate_user_credentials(valid_email, password, min_length)
    assert result["is_valid"] is False
    assert result["error_message"] == expected_message


def test_password_exact_min_length(valid_email, min_length):
    """
    Edge case: password length exactly equal to ``min_password_length`` should be accepted
    provided it meets all other complexity requirements.
    """
    password = "A1b2c3d!"  # 8 characters, meets all complexity rules
    result = validate_user_credentials(valid_email, password, min_length)
    assert result == {"is_valid": True, "error_message": None}


def test_password_just_below_min_length(valid_email, min_length):
    """
    Edge case: password length one character less than the required minimum should be rejected.
    """
    password = "A1b2c3d"  # 7 characters, missing the special character and too short
    result = validate_user_credentials(valid_email, password, min_length)
    assert result["is_valid"] is False
    # The first rule that fails is the length check
    assert result["error_message"] == "Password too short"


def test_multiple_errors_prioritisation(valid_email, min_length):
    """
    When several validation rules fail, the function should return the message for the
    first rule it checks (in this implementation: e‑mail format → length → complexity).
    """
    # Invalid email *and* short password – should report the e‑mail error first.
    result = validate_user_credentials("bad-email", "short", min_length)
    assert result["is_valid"] is False
    assert result["error_message"] == "Invalid e‑mail format"


# ----------------------------------------------------------------------
# Additional parametrisation combining email and password edge cases
# ----------------------------------------------------------------------
@pytest.mark.parametrize(
    "email,password,expected_is_valid,expected_message",
    [
        # Completely valid pair
        ("john.doe@example.com", "StrongPass1!", True, None),
        # Valid email, password missing special char
        ("john.doe@example.com", "StrongPass1", False, "Password must contain a special character"),
        # Invalid email, valid password (error should be email)
        ("john.doeexample.com", "StrongPass1!", False, "Invalid e‑mail format"),
        # Both invalid – email error takes precedence
        ("john.doeexample.com", "weak", False, "Invalid e‑mail format"),
    ],
)
def test_combined_email_password_cases(
    email, password, expected_is_valid, expected_message, min_length
):
    """
    Combined parametrised test that verifies correct handling when both
    e‑mail and password inputs may be invalid.
    """
    result = validate_user_credentials(email, password, min_length)
    assert result["is_valid"] is expected_is_valid
    assert result["error_message"] == expected_message