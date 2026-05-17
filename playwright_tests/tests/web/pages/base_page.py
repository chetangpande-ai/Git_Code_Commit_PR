"""
Base page object model for all web pages.
Provides common functionality for interacting with web elements.
"""

from typing import Optional, List
from playwright.async_api import Page, Locator


class BasePage:
    """Base class for page object models."""
    
    def __init__(self, page: Page):
        """
        Initialize the page object.
        
        Args:
            page: Playwright Page instance
        """
        self.page = page
    
    async def navigate(self, url: str) -> None:
        """Navigate to the specified URL."""
        await self.page.goto(url, wait_until="networkidle")
    
    async def wait_for_load(self) -> None:
        """Wait for page to be fully loaded."""
        await self.page.wait_for_load_state("networkidle")
    
    async def click(self, selector: str) -> None:
        """Click on element matching selector."""
        await self.page.click(selector)
    
    async def fill(self, selector: str, text: str) -> None:
        """Fill input field with text."""
        await self.page.fill(selector, text)
    
    async def get_text(self, selector: str) -> str:
        """Get text content of element."""
        return await self.page.text_content(selector)
    
    async def is_visible(self, selector: str) -> bool:
        """Check if element is visible."""
        return await self.page.is_visible(selector)
    
    async def wait_for_element(self, selector: str, timeout: int = 5000) -> None:
        """Wait for element to be visible."""
        await self.page.wait_for_selector(selector, timeout=timeout)
    
    async def get_all_text(self, selector: str) -> List[str]:
        """Get text from all elements matching selector."""
        return await self.page.locator(selector).all_text_contents()
    
    async def take_screenshot(self, path: str) -> None:
        """Take a screenshot of the page."""
        await self.page.screenshot(path=path)
    
    async def get_title(self) -> str:
        """Get page title."""
        return await self.page.title()
    
    async def get_url(self) -> str:
        """Get current page URL."""
        return self.page.url
