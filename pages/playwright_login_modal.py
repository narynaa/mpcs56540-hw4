class PlaywrightLoginModal:
    def __init__(self, page):
        self.page = page

    def login(self, username, password):
        self.page.locator("#loginusername").fill(username)
        self.page.locator("#loginpassword").fill(password)
        self.page.locator("#logInModal button.btn-primary").click()
