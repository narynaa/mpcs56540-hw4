class PlaywrightProductPage:
    def __init__(self, page):
        self.page = page

    def add_to_cart(self):
        self.page.click("text=Add to cart")
