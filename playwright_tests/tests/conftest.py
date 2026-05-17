"""
Pytest configuration and fixtures for Playwright tests.
Provides shared fixtures for browser, page, and API interactions.
"""

import pytest
from playwright.async_api import async_playwright, Browser, Page, APIRequestContext
from tests.web.pages.google_search_page import GoogleSearchPage
from tests.api.jsonplaceholder_client import JSONPlaceholderAPI


@pytest.fixture(scope="session")
async def browser():
    """Create and manage a browser instance for the entire session."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        yield browser
        await browser.close()


@pytest.fixture
async def page(browser: Browser):
    """Create a new page for each test."""
    page = await browser.new_page()
    yield page
    await page.close()


@pytest.fixture
async def request_context(browser: Browser):
    """Create an API request context for each test."""
    context = await browser.new_context()
    request_context = await context.request
    yield request_context
    await context.close()


@pytest.fixture
async def google_search_page(page: Page):
    """Provide a Google Search page object."""
    return GoogleSearchPage(page)


@pytest.fixture
async def jsonplaceholder_api(request_context: APIRequestContext):
    """Provide a JSONPlaceholder API client."""
    return JSONPlaceholderAPI(request_context)


# Configuration
def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line(
        "markers", "web: mark test as a web test"
    )
    config.addinivalue_line(
        "markers", "api: mark test as an API test"
    )
    config.addinivalue_line(
        "markers", "smoke: mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as a regression test"
    )
