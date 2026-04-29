from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ROWS = (By.CSS_SELECTOR, "#tbodyid tr")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Place Order']")

    NAME_INPUT = (By.ID, "name")
    COUNTRY_INPUT = (By.ID, "country")
    CITY_INPUT = (By.ID, "city")
    CARD_INPUT = (By.ID, "card")
    MONTH_INPUT = (By.ID, "month")
    YEAR_INPUT = (By.ID, "year")
    PURCHASE_BUTTON = (By.XPATH, "//button[text()='Purchase']")

    CONFIRMATION_TEXT = (By.CSS_SELECTOR, ".sweet-alert p")
    OK_BUTTON = (By.CSS_SELECTOR, ".confirm")

    def wait_for_cart(self):
        self.wait.until(EC.presence_of_element_located((By.ID, "tbodyid")))

    def product_names(self):
        self.wait_for_cart()
        rows = self.driver.find_elements(*self.CART_ROWS)
        return [
            row.find_elements(By.TAG_NAME, "td")[1].text
            for row in rows
            if row.find_elements(By.TAG_NAME, "td")
        ]

    def row_count(self):
        self.wait_for_cart()
        return len(self.driver.find_elements(*self.CART_ROWS))

    def delete_product(self, product_name):
        self.wait_for_cart()
        rows = self.driver.find_elements(*self.CART_ROWS)

        for row in rows:
            cells = row.find_elements(By.TAG_NAME, "td")
            if len(cells) > 1 and cells[1].text == product_name:
                row.find_element(By.LINK_TEXT, "Delete").click()
                self.wait.until(EC.staleness_of(row))
                return

        raise AssertionError(f"Product not found in cart: {product_name}")

    def place_order(self):
        self.click(self.PLACE_ORDER_BUTTON)

    def complete_order_form(self):
        self.type(self.NAME_INPUT, "Test User")
        self.type(self.COUNTRY_INPUT, "USA")
        self.type(self.CITY_INPUT, "Chicago")
        self.type(self.CARD_INPUT, "4111111111111111")
        self.type(self.MONTH_INPUT, "12")
        self.type(self.YEAR_INPUT, "2026")
        self.click(self.PURCHASE_BUTTON)

    def confirmation_text(self):
        return self.text_of(self.CONFIRMATION_TEXT)

    def close_confirmation(self):
        self.click(self.OK_BUTTON)
