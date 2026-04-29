from pages.playwright_base_page import PlaywrightBasePage


class PlaywrightHomePage(PlaywrightBasePage):
    def open_login(self):
        self.page.locator("#login2").click()

    def open_signup(self):
        self.page.locator("#signin2").click()

    def open_contact(self):
        self.page.locator("a[data-target='#exampleModal']").click()

    def open_cart(self):
        self.page.locator("#cartur").click()
