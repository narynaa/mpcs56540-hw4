from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from selenium.common.exceptions import StaleElementReferenceException


class HomePage(BasePage):
    LOGIN_LINK = (By.ID, "login2")
    LOGOUT_LINK = (By.ID, "logout2")
    SIGNUP_LINK = (By.ID, "signin2")
    CONTACT_LINK = (By.LINK_TEXT, "Contact")
    CART_LINK = (By.ID, "cartur")
    USERNAME_NAV = (By.ID, "nameofuser")

    PRODUCT_CARDS = (By.CSS_SELECTOR, ".card")
    PRODUCT_TITLES = (By.CSS_SELECTOR, ".card-title a")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".card h5")

    PHONES_CATEGORY = (By.LINK_TEXT, "Phones")
    LAPTOPS_CATEGORY = (By.LINK_TEXT, "Laptops")
    MONITORS_CATEGORY = (By.LINK_TEXT, "Monitors")

    NEXT_BUTTON = (By.ID, "next2")
    PREVIOUS_BUTTON = (By.ID, "prev2")

    def open_login(self):
        self.click(self.LOGIN_LINK)

    def open_signup(self):
        self.click(self.SIGNUP_LINK)

    def open_contact(self):
        self.click(self.CONTACT_LINK)

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.LOGOUT_LINK)

    def username_text(self):
        return self.text_of(self.USERNAME_NAV)

    def login_link_visible(self):
        return self.is_visible(self.LOGIN_LINK)

    def product_count(self):
        self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_CARDS)
        )
        return len(self.driver.find_elements(*self.PRODUCT_CARDS))

    def product_titles(self):
        def get_titles(driver):
            try:
                elements = driver.find_elements(*self.PRODUCT_TITLES)
                titles = [
                    element.text for element in elements if element.text.strip()
                ]
                return titles if titles else False
            except StaleElementReferenceException:
                return False

        return self.wait.until(get_titles)

    def first_product_title_and_price(self):
        self.wait.until(
            EC.visibility_of_all_elements_located(self.PRODUCT_TITLES)
        )
        title = self.driver.find_elements(*self.PRODUCT_TITLES)[0].text
        price = self.driver.find_elements(*self.PRODUCT_PRICES)[0].text
        return title, price

    def click_first_product(self):
        self.wait.until(EC.element_to_be_clickable(self.PRODUCT_TITLES))
        self.driver.find_elements(*self.PRODUCT_TITLES)[0].click()

    def wait_until_titles_change_from(self, old_titles):
        self.wait.until(lambda driver: self.product_titles() != old_titles)

    def wait_until_titles_equal(self, expected_titles):
        self.wait.until(lambda driver: self.product_titles() == expected_titles)

    def select_phones_category(self):
        self.click(self.PHONES_CATEGORY)

    def click_next(self):
        self.click(self.NEXT_BUTTON)

    def click_previous(self):
        self.click(self.PREVIOUS_BUTTON)

    def username_nav_is_cleared(self):
        elements = self.driver.find_elements(*self.USERNAME_NAV)
        return (
            len(elements) == 0
            or not elements[0].is_displayed()
            or elements[0].text.strip() == ""
        )
