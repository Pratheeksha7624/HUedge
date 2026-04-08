import pytest
from playwright.sync_api import sync_playwright
from config import Base_Url

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False, slow_mo=1000)
        page=browser.new_page()
        page.goto(Base_Url)
        yield page
        browser.close()