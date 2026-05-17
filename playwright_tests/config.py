"""
Playwright configuration for tests.
Defines browser configurations, timeouts, and other settings.
"""

# Browser configurations
BROWSER_CONFIGS = {
    "chromium": {
        "headless": True,
        "slow_mo": 0,  # Slow down operations by X milliseconds
        "args": [
            "--disable-notifications",
            "--disable-popup-blocking",
            "--disable-extensions",
        ]
    },
    "firefox": {
        "headless": True,
        "slow_mo": 0,
    },
    "webkit": {
        "headless": True,
        "slow_mo": 0,
    }
}

# Page configurations
PAGE_CONFIG = {
    "viewport": {"width": 1280, "height": 720},
    "timeout": 10000,  # 10 seconds
    "is_mobile": False,
}

# API configurations
API_CONFIG = {
    "timeout": 10000,  # 10 seconds
}

# Test configurations
TEST_CONFIG = {
    "screenshot_on_failure": True,
    "screenshot_dir": "screenshots",
    "video_on_failure": False,
    "video_dir": "videos",
}

# URLs
URLS = {
    "google": "https://www.google.com",
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
}
