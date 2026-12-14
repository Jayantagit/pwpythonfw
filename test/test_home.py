from playwright.sync_api import Page,sync_playwright,expect
import pytest


@pytest.mark.smoke
def test_homeUI(page: Page, appNav, getHomePage): 
    page.wait_for_timeout(3000)
    expect(getHomePage.sign_in_link).to_be_visible()
    expect(getHomePage.orders_link).to_contain_text("Returns")
    expect(getHomePage.search_box).to_be_visible()
    getHomePage.fill_search_box("laptop")