import pytest

@pytest.fixture
def appNav(page):
    page.goto("https://www.amazon.in/")