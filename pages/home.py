import allure

from pages.basepage import BasePage


class HomePage(BasePage):

    def __init__(self, page):
        super().__init__(page)
        self.sign_in_link = self.page.get_by_role("link", name="Hello, sign in Account & Lists")
        self.orders_link = self.page.locator("#nav-orders")
        self.search_box = self.page.get_by_role("searchbox", name="Search Amazon.in")
        
    @allure.step("Fill the search box with text: {search_text}")
    def fill_search_box(self, search_text):
        self.search_box.fill(search_text)
        self.search_box.press("Enter")    