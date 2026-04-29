class PlaywrightBasePage:
    BASE_URL = "https://www.demoblaze.com/"

    def __init__(self, page):
        self.page = page

    def open(self):
        self.page.goto(self.BASE_URL)

    def click_and_accept_alert(self, click_action):
        alert_text = {}

        def handle_dialog(dialog):
            alert_text["message"] = dialog.message
            dialog.accept()

        self.page.once("dialog", handle_dialog)

        click_action()

        for _ in range(20):
            if "message" in alert_text:
                return alert_text["message"]
            self.page.wait_for_timeout(500)

        raise AssertionError("Expected alert did not appear.")
