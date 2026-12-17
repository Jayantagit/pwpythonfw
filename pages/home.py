import allure
from urllib.parse import urljoin

from pages.basepage import BasePage


class HomePage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.sign_in_link = self.page.get_by_role("link", name="Hello, sign in Account & Lists")
        self.orders_link = self.page.locator("#nav-orders")
        self.search_box = self.page.locator("#twotabsearchtextbox")
        
    @allure.step("Fill the search box with text: {search_text}")
    def fill_search_box(self, search_text):
        self.search_box.wait_for(state="visible", timeout=60000)
        self.search_box.fill(search_text)
        self.search_box.press("Enter")

    @allure.step("Select the first iPhone from the search results")
    def select_first_iphone(self):
        first_product = self.page.locator(
            'div[data-asin]:not([data-asin=""]) a[href*="/dp/"]'
        ).first
        product_url = first_product.get_attribute("href")
        self.page.goto(urljoin("https://www.amazon.in/", product_url))

    @allure.step("Add the selected iPhone to cart")
    def add_selected_iphone_to_cart(self):
        product_heading = self.page.get_by_role("heading", level=1).first
        product_name = product_heading.inner_text()
        self.page.get_by_role("button", name="Add to cart", exact=True).click()
        return product_name

    @allure.step("Open the shopping cart")
    def open_cart(self):
        self.page.goto("https://www.amazon.in/gp/cart/view.html")