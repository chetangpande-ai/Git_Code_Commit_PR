"""email_validator.py

A tiny, production‑ready module that validates an e‑mail address
against a reasonable subset of the RFC 5322 specification.

The public entry point is :func:`validate_email`, which returns a
dictionary compatible with the test scenario:

>>> validate_email("test@example.com")
{'is_valid': True}

The implementation is defensive: it validates input types,
handles unexpected errors gracefully, and is fully typed and
documented.

Typical usage
-------------

>>> from email_validator import validate_email
>>> result = validate_email("user@domain.com")
>>> if result["is_valid"]:
...     print("Valid e‑mail")
... else:
...     print("Invalid e‑mail")
"""

from __future__ import annotations

import re
from typing import Any, Dict

__all__ = ["validate_email", "EmailValidationError"]

# A simplified RFC‑5322‑compatible regular expression.
# It allows Unicode characters in the local‑part and domain,
# and restricts the overall length to a sensible maximum.
_EMAIL_REGEX = re.compile(
    r"(?i)^(?=.{1,254}$)"                     # Overall length limit
    r"(?P<local>[\w!#$%&'*+/=?^`{|}~-]+(?:\.[\w!#$%&'*+/=?^`{|}~-]+)*)"
    r"@"
    r"(?P<domain>(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,})$",
    re.IGNORECASE,
)


class EmailValidationError(Exception):
    """Base class for errors raised by :func:`validate_email`."""

    def __init__(self, message: str, *, value: Any = None) -> None:
        super().__init__(message)
        self.value = value


def _is_valid_email(email: str) -> bool:
    """
    Return ``True`` if *email* matches the compiled e‑mail regular expression.

    This helper is deliberately private – it assumes the caller has already
    performed type checking and any required sanitisation.

    Parameters
    ----------
    email: str
        The e‑mail address to test. Must be a non‑empty string.

    Returns
    -------
    bool
        ``True`` if the address appears syntactically valid, ``False`` otherwise.
    """
    # The regex is anchored, so a full match is required.
    return bool(_EMAIL_REGEX.fullmatch(email))


def validate_email(email: Any) -> Dict[str, bool]:
    """
    Validate an e‑mail address and return a result dictionary.

    The function is defensive: it checks that *email* is a string,
    strips surrounding whitespace, and catches unexpected exceptions.
    On success the returned mapping contains the key ``"is_valid"``
    with a boolean value.

    Parameters
    ----------
    email: Any
        The value to validate. Expected to be a string; otherwise a
        :class:`EmailValidationError` is raised.

    Returns
    -------
    dict[str, bool]
        ``{'is_valid': <bool>}`` where ``True`` indicates a syntactically
        correct e‑mail address.

    Raises
    ------
    EmailValidationError
        If *email* is not a string or is an empty string after stripping.
    """
    try:
        if not isinstance(email, str):
            raise EmailValidationError(
                "Email must be a string.", value=email
            )

        # Normalise the input – remove leading/trailing whitespace.
        normalized = email.strip()
        if not normalized:
            raise EmailValidationError(
                "Email string is empty after stripping whitespace.", value=email
            )

        is_valid = _is_valid_email(normalized)
        return {"is_valid": is_valid}

    except EmailValidationError:
        # Re‑raise known validation errors unchanged.
        raise
    except Exception as exc:  # pragma: no cover – defensive fallback
        # Any unexpected error is wrapped so callers get a consistent type.
        raise EmailValidationError(
            f"Unexpected error during e‑mail validation: {exc}",
            value=email,
        ) from exc


if __name__ == "__main__":
    # Simple manual test when the module is executed directly.
    import json
    import sys

    if len(sys.argv) != 2:
        print("Usage: python -m email_validator <email>", file=sys.stderr)
        sys.exit(1)

    try:
        result = validate_email(sys.argv[1])
        print(json.dumps(result))
    except EmailValidationError as err:
        print(json.dumps({"is_valid": False, "error": str(err)}))
        sys.exit(1)