from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".name")
    PRICE = (By.CSS_SELECTOR, ".price-container")
    ADD_TO_CART_BUTTON = (By.LINK_TEXT, "Add to cart")

    def product_title(self):
        return self.text_of(self.TITLE)

    def product_price(self):
        return self.text_of(self.PRICE)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
