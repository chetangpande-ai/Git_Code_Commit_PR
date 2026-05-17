"""user_authentication.py

A small, production‑ready module that validates a user's e‑mail address and
password according to common security rules.

The public entry point is :func:`validate_user_credentials`.  It returns a
dictionary with the keys ``is_valid`` (bool) and ``error_message`` (str or
``None``) that matches the format expected by the test suite.

Typical usage
-------------

>>> from user_authentication import validate_user_credentials
>>> result = validate_user_credentials(
...     email="user@example.com",
...     password="SecurePass123!",
...     min_password_length=8,
... )
>>> result
{'is_valid': True, 'error_message': None}
"""

from __future__ import annotations

import re
from typing import Dict, Optional

# Regular expression for a reasonably strict e‑mail validation.
# It follows the general format <local-part>@<domain> and allows most
# characters permitted by RFC 5322 without getting overly complex.
_EMAIL_REGEX = re.compile(
    r"(^[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+)*"
    r"@"
    r"(?:[A-Z0-9-]+\.)+[A-Z]{2,}$)",
    re.IGNORECASE,
)

# Regular expression that ensures the password contains at least one
# uppercase letter, one lowercase letter, one digit and one special character.
_PASSWORD_COMPLEXITY_REGEX = re.compile(
    r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s]).+$"
)


def _is_valid_email(email: str) -> bool:
    """Return ``True`` if *email* matches the e‑mail regular expression.

    The function is deliberately simple – it does not attempt to verify
    that the domain actually exists, only that the string is syntactically
    correct.
    """
    return bool(_EMAIL_REGEX.fullmatch(email))


def _is_valid_password(
    password: str, min_length: int = 8, require_complexity: bool = True
) -> bool:
    """Validate *password* against length and optional complexity rules.

    Parameters
    ----------
    password: str
        The password to validate.
    min_length: int, default 8
        Minimum number of characters required.
    require_complexity: bool, default True
        When ``True`` the password must contain at least one uppercase
        letter, one lowercase letter, one digit and one special character.

    Returns
    -------
    bool
        ``True`` if the password satisfies all requested constraints.
    """
    if len(password) < min_length:
        return False

    if require_complexity and not _PASSWORD_COMPLEXITY_REGEX.search(password):
        return False

    return True


def validate_user_credentials(
    email: str,
    password: str,
    min_password_length: int = 8,
) -> Dict[str, Optional[object]]:
    """Validate an e‑mail address and password.

    The function performs defensive checks on the inputs, validates the
    e‑mail format, checks the password length, and (optionally) enforces a
    minimal complexity rule.

    Parameters
    ----------
    email: str
        The e‑mail address supplied by the user.
    password: str
        The password supplied by the user.
    min_password_length: int, optional
        Minimum length for the password; defaults to ``8``.

    Returns
    -------
    dict
        A mapping with two keys:
        * ``is_valid`` (bool) – ``True`` when both e‑mail and password are
          valid.
        * ``error_message`` (str or ``None``) – ``None`` on success,
          otherwise a human‑readable description of the first validation
          failure encountered.

    Raises
    ------
    TypeError
        If any of the arguments are not of the expected type.
    ValueError
        If ``min_password_length`` is not a positive integer.
    """
    # ------------------------------------------------------------------
    # Defensive type checking
    # ------------------------------------------------------------------
    if not isinstance(email, str):
        raise TypeError("email must be a string")
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if not isinstance(min_password_length, int):
        raise TypeError("min_password_length must be an integer")
    if min_password_length <= 0:
        raise ValueError("min_password_length must be a positive integer")

    # ------------------------------------------------------------------
    # Validation logic
    # ------------------------------------------------------------------
    if not email:
        return {"is_valid": False, "error_message": "Email address is required."}

    if not _is_valid_email(email):
        return {"is_valid": False, "error_message": "Invalid e‑mail format."}

    if not password:
        return {"is_valid": False, "error_message": "Password is required."}

    if not _is_valid_password(password, min_length=min_password_length):
        # Provide a helpful, but not overly specific, error message.
        return {
            "is_valid": False,
            "error_message": (
                f"Password must be at least {min_password_length} characters "
                "long and include uppercase, lowercase, digit, and special "
                "character."
            ),
        }

    # All checks passed
    return {"is_valid": True, "error_message": None}


__all__ = ["validate_user_credentials"]