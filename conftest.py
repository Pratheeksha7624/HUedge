import pytest
import allure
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

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report =outcome.get_result()

    if report.when == "call" and report.failed:
        page=item.funcargs.get("page")

        if page:
            allure.attach(
                page.screenshot(),
                name="Failed_screenshot",
                attachment_type=allure.attachment_type.PNG
            )