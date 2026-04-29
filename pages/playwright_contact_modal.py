class PlaywrightContactModal:
    def __init__(self, page):
        self.page = page

    def submit_message(self, email, name, message):
        self.page.locator("#recipient-email").fill(email)
        self.page.locator("#recipient-name").fill(name)
        self.page.locator("#message-text").fill(message)
        self.page.locator("#exampleModal button.btn-primary").click()
