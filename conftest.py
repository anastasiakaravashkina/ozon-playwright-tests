import pytest
from playwright.sync_api import sync_playwright
import os

@pytest.fixture(scope="function")
def page():
    profile_path = os.path.join(os.path.dirname(__file__), "chrome_profile")
    
    with sync_playwright() as p:
        browser = p.chromium.launch_persistent_context(
            user_data_dir=profile_path,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        page = browser.new_page()
        yield page
        browser.close()