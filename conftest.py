from operator import call

import allure
import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from pages.home import HomePage

# # Replace pytest-playwright's deprecated fixture method.
# @pytest.fixture(scope="session")
# def base_url(pytestconfig):
#     return (
#         pytestconfig.getoption("--base-url")
#         or pytestconfig.getini("base_url")
#         or None
#     )

@pytest.fixture
def appNav(page):
    page.goto("https://www.amazon.in/", wait_until="domcontentloaded", timeout=60000)

@pytest.fixture
def getHomePage(page):
    return HomePage(page) 

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    status = outcome.get_result()
    if status.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_path = f"screenshots/{item.name}.png"
            try:
                page.screenshot(path=screenshot_path, timeout=10000)
            except PlaywrightTimeoutError:
                allure.attach("Screenshot timed out", name="Screenshot Error", attachment_type=allure.attachment_type.TEXT)
            else:
                allure.attach.file(screenshot_path, name="Screenshot", attachment_type=allure.attachment_type.PNG)