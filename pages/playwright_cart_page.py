class PlaywrightCartPage:
    def __init__(self, page):
        self.page = page

    def place_order(self):
        self.page.locator("button:text('Place Order')").click()

    def purchase(self):
        self.page.locator("#orderModal button:text('Purchase')").click()

    def fill_order_form(
        self, name="", country="", city="", card="", month="", year=""
    ):
        self.page.locator("#name").fill(name)
        self.page.locator("#country").fill(country)
        self.page.locator("#city").fill(city)
        self.page.locator("#card").fill(card)
        self.page.locator("#month").fill(month)
        self.page.locator("#year").fill(year)
