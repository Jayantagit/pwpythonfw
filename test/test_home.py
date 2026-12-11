from playwright.sync_api import Page,sync_playwright,expect
import pytest
from pages.home import HomePage
@pytest.mark.smoke
def test_homeUI(page: Page, appNav): 
    page.wait_for_timeout(3000)
    home_page = HomePage(page)
    expect(home_page.sign_in_link).to_be_visible()
    expect(home_page.orders_link).to_contain_text("Returns")
    expect(home_page.search_box).to_be_visible()
    home_page.fill_search_box("laptop")