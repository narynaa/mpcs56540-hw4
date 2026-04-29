from pages.playwright_home_page import PlaywrightHomePage
from pages.playwright_login_modal import PlaywrightLoginModal
from pages.playwright_signup_modal import PlaywrightSignupModal
from pages.playwright_contact_modal import PlaywrightContactModal
from pages.playwright_cart_page import PlaywrightCartPage


def test_invalid_input_login_wrong_credentials(page):
    """
    Category: Invalid input
    Area 1 from ex 1
    """
    # Arrange
    home = PlaywrightHomePage(page)
    login = PlaywrightLoginModal(page)

    home.open()
    home.open_login()

    page.locator("#loginusername").fill("not_a_real_user_12345")
    page.locator("#loginpassword").fill("bad_password")

    # Screenshot the unhappy-path setup before triggering the alert
    page.screenshot(path="screenshots/01_invalid_input.png", full_page=True)

    # Act
    alert_message = home.click_and_accept_alert(
        lambda: login.login("not_a_real_user_12345", "bad_password")
    )

    # Assert
    assert alert_message == "User does not exist."


def test_boundary_edge_empty_signup_fields(page):
    """
    Category: Boundary / edge
    Area 11 from ex 1
    """
    # Arrange
    home = PlaywrightHomePage(page)
    signup = PlaywrightSignupModal(page)

    home.open()
    home.open_signup()

    page.locator("#sign-username").fill("")
    page.locator("#sign-password").fill("")

    # Screenshot the unhappy-path setup before triggering the alert
    page.screenshot(path="screenshots/02_boundary_edge.png", full_page=True)

    # Act
    alert_message = home.click_and_accept_alert(lambda: signup.signup("", ""))

    # Assert
    assert alert_message == "Please fill out Username and Password."


def test_equivalence_class_invalid_contact_email_still_sends_message(page):
    """
    Category: Equivalence class
    Area 3 from ex 1
    """
    # Arrange
    home = PlaywrightHomePage(page)
    contact = PlaywrightContactModal(page)

    home.open()
    home.open_contact()

    # Fill the invalid email equivalence class value before screenshot
    page.locator("#recipient-email").fill("not-an-email")
    page.locator("#recipient-name").fill("QA Tester")
    page.locator("#message-text").fill(
        "Testing invalid email equivalence class"
    )

    # Screenshot the unhappy-path setup before triggering the alert
    page.screenshot(path="screenshots/03_equivalence_class.png", full_page=True)

    # Act
    alert_message = home.click_and_accept_alert(
        lambda: page.locator("#exampleModal button.btn-primary").click()
    )

    # Assert
    assert alert_message == "Thanks for the message!!"


def test_exception_handling_remove_product_from_empty_cart(page):
    """
    Category: Exception handling
    Area 10 from ex 1
    """
    # Arrange
    home = PlaywrightHomePage(page)

    home.open()
    home.open_cart()

    # Screenshot the empty-cart execution state
    page.locator("#page-wrapper").screenshot(
        path="screenshots/04_exception_handling.png"
    )

    # Act
    product_rows = page.locator("#tbodyid tr")
    delete_links = page.locator("#tbodyid a:text('Delete')")

    # Assert
    assert product_rows.count() == 0
    assert delete_links.count() == 0


def test_business_logic_checkout_requires_name_and_credit_card(page):
    """
    Category: Business logic
    Area 9 from ex 1
    """
    # Arrange
    home = PlaywrightHomePage(page)
    cart = PlaywrightCartPage(page)

    home.open()
    home.open_cart()
    cart.place_order()

    cart.fill_order_form(
        name="", country="USA", city="Chicago", card="", month="12", year="2026"
    )

    page.locator("#orderModal .modal-content").wait_for(state="visible")

    page.locator("#orderModal .modal-content").screenshot(
        path="screenshots/05_business_logic.png"
    )

    # Act
    alert_message = home.click_and_accept_alert(lambda: cart.purchase())

    # Assert
    assert alert_message == "Please fill out Name and Creditcard."
