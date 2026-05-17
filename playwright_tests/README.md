# 🎭 Playwright Testing Framework

A comprehensive, modular testing framework for web and API testing using Playwright with Python. Includes page object models, API client abstractions, and ready-to-run test suites.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Scenarios](#test-scenarios)
- [API Reference](#api-reference)
- [Best Practices](#best-practices)

---

## ✨ Features

### Web Testing
- ✅ Page Object Model (POM) architecture
- ✅ Async/await support with Playwright
- ✅ Google Search automation examples
- ✅ Screenshot and video recording on failure
- ✅ Element interaction helpers

### API Testing
- ✅ Modular API client base class
- ✅ JSONPlaceholder API client (CRUD operations)
- ✅ Request/response validation
- ✅ Error handling and retries
- ✅ Support for GET, POST, PUT, DELETE

### Testing Features
- ✅ Pytest integration with markers (web, api, smoke, regression)
- ✅ Async test support
- ✅ Fixtures and conftest organization
- ✅ Multiple browser support (Chromium, Firefox, WebKit)
- ✅ Test reporting and logging

---

## 🏗️ Architecture

### Overall System Architecture

```
┌──────────────────────────────────────────────────────────────┐
│               Playwright Testing Framework                   │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────┐  ┌──────────────────┐                 │
│  │  Web Testing    │  │  API Testing     │                 │
│  │  Layer          │  │  Layer           │                 │
│  └────────┬────────┘  └────────┬─────────┘                 │
│           │                    │                            │
│           ▼                    ▼                            │
│  ┌─────────────────┐  ┌──────────────────┐                 │
│  │  Page Objects   │  │  API Clients     │                 │
│  │  - BasePage     │  │  - BaseAPIClient │                 │
│  │  - GooglePage   │  │  - JSONPhAPI     │                 │
│  └────────┬────────┘  └────────┬─────────┘                 │
│           │                    │                            │
│           ▼                    ▼                            │
│  ┌─────────────────────────────────┐                       │
│  │  Playwright Core                │                       │
│  │  - Browser                      │                       │
│  │  - Page                         │                       │
│  │  - APIRequestContext            │                       │
│  └────────┬────────────────────────┘                       │
│           │                                                 │
│           ▼                                                 │
│  ┌─────────────────────────────────┐                       │
│  │  Applications                   │                       │
│  │  - google.com                   │                       │
│  │  - jsonplaceholder.typicode.com │                       │
│  └─────────────────────────────────┘                       │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### Web Testing Architecture

```
┌───────────────────────────────────┐
│      Test Suite                   │
│  (test_google_search.py)          │
└───────────────┬───────────────────┘
                │
                ▼
┌───────────────────────────────────┐
│   GoogleSearchPage                │
│   (Page Object Model)             │
│                                   │
│  ├─ navigate_to_home()            │
│  ├─ search(query)                 │
│  ├─ get_results()                 │
│  └─ click_result()                │
└───────────────┬───────────────────┘
                │
                ▼
┌───────────────────────────────────┐
│   BasePage                        │
│   (Base Page Object)              │
│                                   │
│  ├─ click(selector)               │
│  ├─ fill(selector, text)          │
│  ├─ get_text(selector)            │
│  └─ wait_for_element()            │
└───────────────┬───────────────────┘
                │
                ▼
┌───────────────────────────────────┐
│   Playwright Page                 │
│   (Browser Automation)            │
└───────────────────────────────────┘
```

### API Testing Architecture

```
┌──────────────────────────────────┐
│   Test Suite                     │
│ (test_jsonplaceholder_api.py)    │
└──────────────┬───────────────────┘
               │
               ▼
┌──────────────────────────────────┐
│  JSONPlaceholderAPI              │
│  (Specific API Client)           │
│                                  │
│  ├─ get_posts()                  │
│  ├─ create_post()                │
│  ├─ get_comments()               │
│  ├─ get_users()                  │
│  └─ get_todos()                  │
└──────────────┬───────────────────┘
               │
               ▼
┌──────────────────────────────────┐
│  BaseAPIClient                   │
│  (Base API Client)               │
│                                  │
│  ├─ get(endpoint)                │
│  ├─ post(endpoint, data)         │
│  ├─ put(endpoint, data)          │
│  └─ delete(endpoint)             │
└──────────────┬───────────────────┘
               │
               ▼
┌──────────────────────────────────┐
│  Playwright APIRequestContext    │
│  (HTTP Client)                   │
└──────────────────────────────────┘
```

### Test Execution Flow

```
┌─────────────────────────┐
│  Pytest runs            │
│  (pytest conftest.py)   │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────────────┐
│  Fixtures initialized           │
│  - browser                      │
│  - page                         │
│  - request_context              │
│  - page objects                 │
│  - API clients                  │
└────────────┬────────────────────┘
             │
             ▼
┌──────────────────────────────────┐
│  Test execution                  │
│  (async test functions)          │
└────────────┬─────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
    ▼                 ▼
┌─────────┐       ┌─────────┐
│ Web     │       │ API     │
│ Tests   │       │ Tests   │
└────┬────┘       └────┬────┘
     │                 │
     ▼                 ▼
┌──────────────────────────────┐
│  Assertions & Validations    │
│  - HTTP status               │
│  - Response data             │
│  - Page elements             │
└────────────┬─────────────────┘
             │
             ▼
┌──────────────────────────────┐
│  Test Report                 │
│  - Passed/Failed             │
│  - Duration                  │
│  - Screenshots               │
└──────────────────────────────┘
```

---

## 📁 Project Structure

```
playwright_tests/
├── tests/
│   ├── conftest.py                      # Pytest fixtures
│   ├── pytest.ini                       # Pytest configuration
│   │
│   ├── web/
│   │   ├── pages/
│   │   │   ├── __init__.py
│   │   │   ├── base_page.py            # Base page object model
│   │   │   └── google_search_page.py   # Google Search page object
│   │   │
│   │   └── specs/
│   │       ├── __init__.py
│   │       └── test_google_search.py   # Google Search tests
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── base_api_client.py          # Base API client
│   │   ├── jsonplaceholder_client.py   # JSONPlaceholder API client
│   │   │
│   │   └── specs/
│   │       ├── __init__.py
│   │       └── test_jsonplaceholder_api.py  # API tests
│   │
│   ├── utils/
│   │   └── __init__.py
│   │
│   └── fixtures/
│       └── __init__.py
│
├── config.py                            # Configuration settings
├── requirements.txt                     # Python dependencies
├── README.md                            # This file
├── .env.example                         # Environment template
└── pytest.ini                           # Pytest configuration
```

---

## 🚀 Installation

### Prerequisites
- Python 3.9+
- pip or UV package manager
- Git

### Step 1: Clone/Setup Project

```bash
cd playwright_tests
```

### Step 2: Create Virtual Environment

```bash
# Using UV (recommended)
uv venv
uv venv\Scripts\activate  # Windows
source uv venv/bin/activate  # Unix

# Or using venv
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Unix
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers

```bash
playwright install chromium
# Or install all browsers
playwright install
```

### Step 5: Create Environment File

```bash
cp .env.example .env
# Edit .env if needed
```

---

## ⚙️ Configuration

### config.py

Main configuration file with browser settings, URLs, and timeouts:

```python
BROWSER_CONFIGS = {
    "chromium": {"headless": True, "slow_mo": 0},
    "firefox": {"headless": True, "slow_mo": 0},
}

PAGE_CONFIG = {
    "viewport": {"width": 1280, "height": 720},
    "timeout": 10000,
}

API_CONFIG = {
    "timeout": 10000,
}

URLS = {
    "google": "https://www.google.com",
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
}
```

### pytest.ini

Pytest configuration with markers and logging:

```ini
[pytest]
markers =
    web: Web testing with Playwright
    api: API testing
    smoke: Smoke tests
    regression: Regression tests
asyncio_mode = auto
```

---

## ▶️ Running Tests

### Run All Tests

```bash
pytest
```

### Run by Category

```bash
# Web tests only
pytest tests/web/specs/ -m web

# API tests only
pytest tests/api/specs/ -m api

# Smoke tests only
pytest -m smoke

# Regression tests only
pytest -m regression
```

### Run Specific Test File

```bash
pytest tests/web/specs/test_google_search.py
pytest tests/api/specs/test_jsonplaceholder_api.py
```

### Run Specific Test

```bash
pytest tests/web/specs/test_google_search.py::TestGoogleSearch::test_search_query
```

### Run with Options

```bash
# Verbose output
pytest -v

# Show print statements
pytest -s

# Stop on first failure
pytest -x

# Run in parallel (requires pytest-xdist)
pytest -n auto

# Generate HTML report
pytest --html=report.html --self-contained-html

# Generate JSON report
pytest --json-report --json-report-file=report.json
```

### Run with Markers

```bash
# Run smoke tests only
pytest -m smoke

# Run web tests excluding regression
pytest -m "web and not regression"

# Run all except regression
pytest -m "not regression"
```

---

## 🧪 Test Scenarios

### Web Testing (Google Search)

#### Test Cases

1. **test_navigate_to_google_homepage**
   - Navigate to Google homepage
   - Verify page title and search input visibility

2. **test_search_query**
   - Perform a search query
   - Verify search results are returned

3. **test_search_results_contain_query**
   - Search for a specific query
   - Verify results are relevant

4. **test_search_results_have_valid_urls**
   - Verify all search result URLs are valid
   - Check URL format (http/https)

5. **test_search_multiple_queries**
   - Perform multiple different searches
   - Verify results for each query

6. **test_special_characters_in_search**
   - Test search with special characters
   - Verify graceful handling

### API Testing (JSONPlaceholder)

#### Test Cases

**Posts Endpoints:**
- Get all posts
- Get specific post
- Filter posts by user
- Create new post
- Update post
- Delete post

**Comments Endpoints:**
- Get all comments
- Filter by post ID
- Get specific comment
- Create comment

**Users Endpoints:**
- Get all users
- Get specific user
- Create user
- Verify user fields

**Todos Endpoints:**
- Get all todos
- Filter by user
- Get specific todo

---

## 📚 API Reference

### BasePage

```python
class BasePage:
    """Base class for page objects."""
    
    async def navigate(url: str) -> None
    async def click(selector: str) -> None
    async def fill(selector: str, text: str) -> None
    async def get_text(selector: str) -> str
    async def is_visible(selector: str) -> bool
    async def wait_for_element(selector: str, timeout: int) -> None
    async def take_screenshot(path: str) -> None
```

### GoogleSearchPage

```python
class GoogleSearchPage(BasePage):
    """Google Search page object."""
    
    async def navigate_to_home() -> None
    async def search(query: str) -> None
    async def get_search_results_count() -> int
    async def get_search_result_titles() -> List[str]
    async def get_search_result_urls() -> List[str]
    async def click_first_result() -> None
    async def is_results_page() -> bool
```

### BaseAPIClient

```python
class BaseAPIClient:
    """Base API client."""
    
    async def get(endpoint: str, headers: Optional[Dict], params: Optional[Dict]) -> Dict
    async def post(endpoint: str, json_data: Optional[Dict]) -> Dict
    async def put(endpoint: str, json_data: Optional[Dict]) -> Dict
    async def delete(endpoint: str) -> Dict
    async def get_status(endpoint: str) -> int
```

### JSONPlaceholderAPI

```python
class JSONPlaceholderAPI(BaseAPIClient):
    """JSONPlaceholder API client."""
    
    # Posts
    async def get_posts(user_id: Optional[int]) -> List[Dict]
    async def get_post(post_id: int) -> Dict
    async def create_post(title: str, body: str, user_id: int) -> Dict
    async def update_post(post_id: int, title: str, body: str) -> Dict
    async def delete_post(post_id: int) -> Dict
    
    # Comments
    async def get_comments(post_id: Optional[int]) -> List[Dict]
    async def create_comment(post_id: int, name: str, email: str, body: str) -> Dict
    
    # Users
    async def get_users() -> List[Dict]
    async def get_user(user_id: int) -> Dict
    
    # Todos
    async def get_todos(user_id: Optional[int]) -> List[Dict]
```

---

## 🎯 Best Practices

### 1. Page Object Model (POM)
- Create a page object for each page/feature
- Encapsulate selectors and page logic
- Use descriptive method names

```python
class MyPage(BasePage):
    # Define selectors as class attributes
    SEARCH_INPUT = 'input[name="search"]'
    SUBMIT_BTN = 'button[type="submit"]'
    
    async def search(self, query: str):
        """Perform a search."""
        await self.fill(self.SEARCH_INPUT, query)
        await self.click(self.SUBMIT_BTN)
```

### 2. API Client Design
- Extend BaseAPIClient for specific APIs
- Use meaningful method names
- Handle errors gracefully

```python
class MyAPI(BaseAPIClient):
    async def get_users(self):
        """Get all users."""
        return await self.get("/users")
```

### 3. Test Organization
- Group related tests in classes
- Use descriptive test names
- Apply appropriate markers

```python
@pytest.mark.web
@pytest.mark.smoke
async def test_homepage_loads(page_object):
    """Test that homepage loads."""
    # Test implementation
```

### 4. Fixtures
- Create reusable fixtures in conftest.py
- Use appropriate scopes (session, function, etc.)
- Document fixture purposes

```python
@pytest.fixture
async def my_page(page):
    """Provide page object."""
    return MyPage(page)
```

### 5. Assertions
- Use clear, specific assertions
- Provide meaningful failure messages
- Check both positive and negative cases

```python
assert results_count > 0, "Should have at least one result"
assert "expected" in response, "Response should contain expected value"
```

---

## 🔧 Troubleshooting

### Issue: Tests timeout
**Solution:** Increase timeout in config.py or pytest.ini

```ini
[pytest]
timeout = 60  # Increase to 60 seconds
```

### Issue: Browser not found
**Solution:** Install browsers

```bash
playwright install chromium
```

### Issue: Async tests not running
**Solution:** Ensure asyncio_mode is set in pytest.ini

```ini
[pytest]
asyncio_mode = auto
```

### Issue: Imports not working
**Solution:** Add project root to PYTHONPATH

```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"  # Unix
set PYTHONPATH=%PYTHONPATH%;%cd%  # Windows
```

---

## 📊 Test Reporting

### Generate HTML Report

```bash
pytest --html=report.html --self-contained-html
```

### Generate JSON Report

```bash
pytest --json-report --json-report-file=report.json
```

### View Test Results

```bash
# Show test statistics
pytest -v

# Show timing information
pytest -v --durations=10

# Show coverage
pytest --cov=tests
```

---

## 🤝 Contributing

1. Create new test specs in appropriate directories
2. Follow existing code structure and naming conventions
3. Add appropriate markers to tests
4. Update this README with new test scenarios
5. Ensure all tests pass before committing

---

## 📝 License

MIT License - see LICENSE file for details

---

## 🚀 Quick Start Commands

```bash
# Setup
cd playwright_tests
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium

# Run tests
pytest                              # All tests
pytest -m web                       # Web tests only
pytest -m api                       # API tests only
pytest -m smoke                     # Smoke tests
pytest -v                           # Verbose output
pytest -s                           # Show print statements
pytest --html=report.html           # Generate report
```

---

**Happy Testing! 🎭🚀**
