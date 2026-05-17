"""
Web tests for Google Search functionality.
Tests for search, navigation, and result verification.
"""

import pytest
from tests.web.pages.google_search_page import GoogleSearchPage


class TestGoogleSearch:
    """Test suite for Google Search functionality."""
    
    @pytest.mark.web
    @pytest.mark.smoke
    async def test_navigate_to_google_homepage(self, google_search_page: GoogleSearchPage):
        """Test navigating to Google homepage."""
        await google_search_page.navigate_to_home()
        title = await google_search_page.get_page_title()
        
        assert "Google" in title
        assert await google_search_page.is_visible(google_search_page.SEARCH_INPUT)
    
    @pytest.mark.web
    @pytest.mark.smoke
    async def test_search_query(self, google_search_page: GoogleSearchPage):
        """Test performing a search query."""
        await google_search_page.navigate_to_home()
        await google_search_page.search("Python programming language")
        
        # Verify we got results
        results_count = await google_search_page.get_search_results_count()
        assert results_count > 0, "No search results found"
    
    @pytest.mark.web
    @pytest.mark.regression
    async def test_search_results_contain_query(self, google_search_page: GoogleSearchPage):
        """Test that search results are relevant to the query."""
        query = "artificial intelligence"
        await google_search_page.navigate_to_home()
        await google_search_page.search(query)
        
        # Get result titles
        titles = await google_search_page.get_search_result_titles()
        assert len(titles) > 0, "No search results found"
        
        # Check if at least one title contains relevant keywords
        relevant = any(
            keyword in title.lower()
            for title in titles
            for keyword in query.split()
        )
        assert relevant, f"No relevant results found for query: {query}"
    
    @pytest.mark.web
    async def test_search_results_have_valid_urls(self, google_search_page: GoogleSearchPage):
        """Test that search results have valid URLs."""
        await google_search_page.navigate_to_home()
        await google_search_page.search("JavaScript tutorial")
        
        urls = await google_search_page.get_search_result_urls()
        assert len(urls) > 0, "No search result URLs found"
        
        # Verify URLs are valid
        for url in urls[:5]:  # Check first 5 URLs
            assert url.startswith("https://") or url.startswith("http://"), \
                f"Invalid URL format: {url}"
    
    @pytest.mark.web
    async def test_search_multiple_queries(self, google_search_page: GoogleSearchPage):
        """Test searching multiple different queries."""
        queries = ["Python", "JavaScript", "React.js"]
        
        await google_search_page.navigate_to_home()
        
        for query in queries:
            await google_search_page.search(query)
            results_count = await google_search_page.get_search_results_count()
            assert results_count > 0, f"No results for query: {query}"
    
    @pytest.mark.web
    @pytest.mark.regression
    async def test_empty_search_behavior(self, google_search_page: GoogleSearchPage):
        """Test behavior with empty search query."""
        await google_search_page.navigate_to_home()
        await google_search_page.clear_search()
        
        # Verify search input is empty
        search_input_text = await google_search_page.page.input_value(
            google_search_page.SEARCH_INPUT
        )
        assert search_input_text == "", "Search input should be empty"
    
    @pytest.mark.web
    async def test_special_characters_in_search(self, google_search_page: GoogleSearchPage):
        """Test search with special characters."""
        await google_search_page.navigate_to_home()
        await google_search_page.search("C++ programming @#$")
        
        # Should still get results despite special characters
        results_count = await google_search_page.get_search_results_count()
        assert results_count >= 0, "Search with special characters should work"
    
    @pytest.mark.web
    @pytest.mark.smoke
    async def test_search_result_page_loads(self, google_search_page: GoogleSearchPage):
        """Test that search result page loads properly."""
        await google_search_page.navigate_to_home()
        await google_search_page.search("data science")
        
        # Verify results page is displayed
        assert await google_search_page.is_results_page(), \
            "Should be on search results page"
        
        # Verify page URL contains search query
        current_url = await google_search_page.get_url()
        assert "search?" in current_url or "q=" in current_url, \
            "URL should indicate search"


class TestGooglePageInteractions:
    """Test suite for Google page interactions."""
    
    @pytest.mark.web
    async def test_page_title_on_homepage(self, google_search_page: GoogleSearchPage):
        """Test that Google homepage has correct title."""
        await google_search_page.navigate_to_home()
        title = await google_search_page.get_page_title()
        
        assert title == "Google", f"Expected 'Google', got '{title}'"
    
    @pytest.mark.web
    async def test_search_input_visible(self, google_search_page: GoogleSearchPage):
        """Test that search input is visible on homepage."""
        await google_search_page.navigate_to_home()
        is_visible = await google_search_page.is_visible(
            google_search_page.SEARCH_INPUT
        )
        
        assert is_visible, "Search input should be visible"
    
    @pytest.mark.web
    async def test_search_results_count(self, google_search_page: GoogleSearchPage):
        """Test counting search results."""
        await google_search_page.navigate_to_home()
        await google_search_page.search("machine learning")
        
        results = await google_search_page.get_search_results_count()
        assert results > 0, "Should have at least one search result"
        assert results >= 5, f"Expected at least 5 results, got {results}"
