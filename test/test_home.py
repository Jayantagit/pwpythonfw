import json

from playwright.sync_api import Page,sync_playwright,expect
import pytest
import re

from utils.JsonDataHandling import json_data_from_file


@pytest.mark.smoke
def test_homeUI(page: Page, appNav, getHomePage): 
    page.wait_for_timeout(3000)
    expect(getHomePage.sign_in_link).to_be_visible()
    expect(getHomePage.orders_link).to_contain_text("Returns")
    expect(getHomePage.search_box).to_be_visible()
    getHomePage.fill_search_box("laptop")


@pytest.mark.smoke
def test_add_iphone_to_cart(page: Page, appNav, getHomePage):
    getHomePage.fill_search_box("iphone")

    expect(page).to_have_url(re.compile(r"/s\?.*k=iphone"))
    getHomePage.select_first_iphone()

    product_name = getHomePage.add_selected_iphone_to_cart()
    getHomePage.open_cart()

    expect(page).to_have_title("Amazon.in Shopping Cart")
    expect(page.get_by_text(re.compile(r"Amazon Subtotal \(1 item\)", re.I))).to_be_visible()

    cart_product = page.get_by_text(product_name, exact=False)
    expect(cart_product.first).to_be_visible()

@pytest.mark.sanity
def test_homeUIDD(page: Page, appNav, getHomePage): 
    json_data = json_data_from_file("data\\products.json")
    for product_data in json_data:
        product = product_data["products"]
        page.wait_for_timeout(3000)
        getHomePage.fill_search_box(product)
        expect(page).to_have_url(re.compile(r"/s\?.*k=" + re.escape(product)))
        page.go_back()
   
   