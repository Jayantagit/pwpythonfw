import pytest
from pages.home import HomePage

@pytest.fixture()
def appNav(page):
    page.goto("https://www.amazon.in/")

@pytest.fixture
def getHomePage(page):
    return HomePage(page)   