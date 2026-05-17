# 🚀 Quick Start Guide for Playwright Tests

## 5-Minute Setup

### 1. Install Dependencies
```bash
cd playwright_tests
pip install -r requirements.txt
playwright install chromium
```

### 2. Run Tests
```bash
# Run all tests
pytest

# Run web tests only
pytest -m web

# Run API tests only
pytest -m api

# Run with verbose output
pytest -v
```

---

## Test Structure Quick Reference

### Adding a Web Test

1. **Create Page Object** (`tests/web/pages/my_page.py`):
```python
from tests.web.pages.base_page import BasePage

class MyPage(BasePage):
    SEARCH_BOX = '#search'
    
    async def search(self, query: str):
        await self.fill(self.SEARCH_BOX, query)
```

2. **Create Test** (`tests/web/specs/test_my_page.py`):
```python
@pytest.mark.web
async def test_my_feature(my_page: MyPage):
    await my_page.navigate("https://example.com")
    await my_page.search("test query")
    # Add assertions
```

### Adding an API Test

1. **Create API Client** (if needed):
```python
class MyAPI(BaseAPIClient):
    async def get_items(self):
        return await self.get("/items")
```

2. **Create Test** (`tests/api/specs/test_my_api.py`):
```python
@pytest.mark.api
async def test_get_items(my_api: MyAPI):
    items = await my_api.get_items()
    assert len(items) > 0
```

---

## Common Commands

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run web tests
pytest -m web

# Run API tests
pytest -m api

# Run smoke tests (fast)
pytest -m smoke

# Run specific test file
pytest tests/web/specs/test_google_search.py

# Run specific test
pytest tests/web/specs/test_google_search.py::TestGoogleSearch::test_search_query

# Generate HTML report
pytest --html=report.html

# Run tests in parallel
pytest -n auto

# Stop on first failure
pytest -x

# Show print statements
pytest -s

# Show slowest tests
pytest --durations=10
```

---

## Project Layout

```
playwright_tests/
├── tests/
│   ├── web/
│   │   ├── pages/       ← Page objects
│   │   └── specs/       ← Web tests
│   ├── api/
│   │   ├── *.py         ← API clients
│   │   └── specs/       ← API tests
│   └── conftest.py      ← Fixtures
├── config.py            ← Settings
├── requirements.txt     ← Dependencies
└── README.md            ← Full docs
```

---

## Example: Google Search Test

```python
@pytest.mark.web
async def test_google_search(google_search_page):
    # Navigate
    await google_search_page.navigate_to_home()
    
    # Search
    await google_search_page.search("Python programming")
    
    # Verify
    results = await google_search_page.get_search_results_count()
    assert results > 0
```

## Example: API Test

```python
@pytest.mark.api
async def test_get_posts(jsonplaceholder_api):
    # Get data
    posts = await jsonplaceholder_api.get_posts()
    
    # Verify
    assert len(posts) == 100
    assert all("id" in p for p in posts)
```

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Tests timeout | Increase timeout in pytest.ini |
| Browser not found | Run `playwright install chromium` |
| Async errors | Check `asyncio_mode = auto` in pytest.ini |

---

## Next Steps

1. ✅ Run the example tests: `pytest -m smoke`
2. ✅ Create a new page object for your app
3. ✅ Add tests for your scenarios
4. ✅ Run tests regularly in CI/CD

---

**Happy Testing! 🎭**
