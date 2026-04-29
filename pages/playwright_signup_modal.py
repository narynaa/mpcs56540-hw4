class PlaywrightSignupModal:
    def __init__(self, page):
        self.page = page

    def signup(self, username, password):
        self.page.locator("#sign-username").fill(username)
        self.page.locator("#sign-password").fill(password)
        self.page.locator("#signInModal button.btn-primary").click()
