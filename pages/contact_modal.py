from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ContactModal(BasePage):
    EMAIL_INPUT = (By.ID, "recipient-email")
    NAME_INPUT = (By.ID, "recipient-name")
    MESSAGE_INPUT = (By.ID, "message-text")
    SEND_BUTTON = (By.XPATH, "//button[text()='Send message']")
    MODAL = (By.ID, "exampleModal")

    def submit_message(self, email, name, message):
        self.type(self.EMAIL_INPUT, email)
        self.type(self.NAME_INPUT, name)
        self.type(self.MESSAGE_INPUT, message)
        self.click(self.SEND_BUTTON)

    def modal_is_closed(self):
        return self.wait_for_invisible(self.MODAL)
