"""
Google Search page object model.
Provides methods to interact with Google search functionality.
"""

from typing import List
from tests.web.pages.base_page import BasePage


class GoogleSearchPage(BasePage):
    """Page object for Google Search."""
    
    # Selectors
    SEARCH_INPUT = 'input[name="q"]'
    SEARCH_BUTTON = 'input[value="Google Search"]'
    FEELING_LUCKY_BUTTON = 'input[value="I\'m Feeling Lucky"]'
    RESULTS_CONTAINER = '#search'
    RESULT_ITEM = 'div.g'
    RESULT_TITLE = 'a > h3'
    RESULT_URL = 'a'
    RESULT_DESCRIPTION = 'span.st'
    SUGGESTED_SEARCHES = 'div.mN8qf'
    
    async def navigate_to_home(self) -> None:
        """Navigate to Google homepage."""
        await self.navigate("https://www.google.com")
    
    async def search(self, query: str) -> None:
        """
        Perform a search with the given query.
        
        Args:
            query: Search query string
        """
        await self.fill(self.SEARCH_INPUT, query)
        # Press Enter to search
        await self.page.press(self.SEARCH_INPUT, "Enter")
        await self.wait_for_load()
    
    async def get_search_results_count(self) -> int:
        """Get the number of search results displayed."""
        results = await self.page.locator(self.RESULT_ITEM).count()
        return results
    
    async def get_search_result_titles(self) -> List[str]:
        """
        Get all search result titles.
        
        Returns:
            List of result titles
        """
        titles = await self.page.locator(self.RESULT_TITLE).all_text_contents()
        return [t.strip() for t in titles if t.strip()]
    
    async def get_search_result_urls(self) -> List[str]:
        """
        Get all search result URLs.
        
        Returns:
            List of result URLs
        """
        results = []
        elements = await self.page.locator(self.RESULT_ITEM).all()
        for element in elements:
            url_element = await element.query_selector('a')
            if url_element:
                href = await url_element.get_attribute('href')
                if href and href.startswith('http'):
                    results.append(href)
        return results
    
    async def click_first_result(self) -> None:
        """Click on the first search result."""
        first_result = self.page.locator(self.RESULT_ITEM).first.locator('a').first
        await first_result.click()
        await self.wait_for_load()
    
    async def get_page_title(self) -> str:
        """Get the page title."""
        return await self.get_title()
    
    async def is_results_page(self) -> bool:
        """Check if we're on a results page."""
        return await self.is_visible(self.RESULTS_CONTAINER)
    
    async def get_suggested_searches(self) -> List[str]:
        """Get suggested searches if available."""
        if await self.is_visible(self.SUGGESTED_SEARCHES):
            suggestions = await self.page.locator(self.SUGGESTED_SEARCHES).all_text_contents()
            return [s.strip() for s in suggestions if s.strip()]
        return []
    
    async def clear_search(self) -> None:
        """Clear the search input field."""
        await self.page.fill(self.SEARCH_INPUT, "")
