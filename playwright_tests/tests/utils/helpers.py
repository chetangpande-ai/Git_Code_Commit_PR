"""
Common test utilities and helper functions.
"""

import asyncio
import logging
from datetime import datetime
from typing import Any, Callable, Optional


logger = logging.getLogger(__name__)


async def retry_async(
    func: Callable,
    max_retries: int = 3,
    delay: float = 1.0,
    backoff: float = 1.0,
    exception_type: type = Exception,
) -> Any:
    """
    Retry an async function with exponential backoff.
    
    Args:
        func: Async function to retry
        max_retries: Maximum number of retries
        delay: Initial delay between retries in seconds
        backoff: Backoff multiplier
        exception_type: Exception type to catch and retry on
        
    Returns:
        Function result
        
    Raises:
        The last exception if all retries fail
    """
    last_exception = None
    current_delay = delay
    
    for attempt in range(max_retries):
        try:
            return await func()
        except exception_type as e:
            last_exception = e
            if attempt < max_retries - 1:
                logger.warning(f"Attempt {attempt + 1} failed. Retrying in {current_delay}s...")
                await asyncio.sleep(current_delay)
                current_delay *= backoff
            else:
                logger.error(f"All {max_retries} attempts failed")
    
    raise last_exception


def get_timestamp() -> str:
    """Get current timestamp as string."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename by removing invalid characters.
    
    Args:
        filename: Original filename
        
    Returns:
        Sanitized filename
    """
    invalid_chars = r'<>:"/\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, "_")
    return filename


class TestDataBuilder:
    """Builder for creating test data."""
    
    def __init__(self):
        """Initialize test data builder."""
        self.data = {}
    
    def add_field(self, key: str, value: Any) -> "TestDataBuilder":
        """Add a field to test data."""
        self.data[key] = value
        return self
    
    def add_user(self, name: str, email: str) -> "TestDataBuilder":
        """Add user data."""
        self.data["user"] = {"name": name, "email": email}
        return self
    
    def add_post(self, title: str, body: str) -> "TestDataBuilder":
        """Add post data."""
        self.data["post"] = {"title": title, "body": body}
        return self
    
    def build(self) -> dict:
        """Build and return test data."""
        return self.data


class AssertionHelper:
    """Helper for common assertions."""
    
    @staticmethod
    def assert_not_empty(value: Any, message: str = "") -> None:
        """Assert that value is not empty."""
        assert value, f"Expected non-empty value. {message}"
    
    @staticmethod
    def assert_contains(container: Any, item: Any, message: str = "") -> None:
        """Assert that container contains item."""
        assert item in container, f"Expected {item} in {container}. {message}"
    
    @staticmethod
    def assert_equals_ignore_case(str1: str, str2: str, message: str = "") -> None:
        """Assert that strings are equal ignoring case."""
        assert str1.lower() == str2.lower(), \
            f"Expected '{str1}' to equal '{str2}' (case-insensitive). {message}"
    
    @staticmethod
    def assert_matches_pattern(value: str, pattern: str, message: str = "") -> None:
        """Assert that value matches regex pattern."""
        import re
        assert re.search(pattern, value), \
            f"Expected '{value}' to match pattern '{pattern}'. {message}"
