import time
import uuid

from pages.home_page import HomePage
from pages.login_modal import LoginModal
from pages.signup_modal import SignupModal
from pages.contact_modal import ContactModal
from pages.product_page import ProductPage
from pages.cart_page import CartPage

from selenium.common.exceptions import TimeoutException


def unique_user():
    username = f"user_{uuid.uuid4().hex[:8]}"
    password = "Password123"
    return username, password


def create_account(driver, username, password):
    home = HomePage(driver)
    signup = SignupModal(driver)

    home.open()
    home.open_signup()
    signup.signup(username, password)

    alert_text = signup.accept_alert()
    assert "Sign up successful" in alert_text


def login(driver, username, password):
    home = HomePage(driver)
    login_modal = LoginModal(driver)

    home.open()
    home.open_login()
    login_modal.login(username, password)

    assert username in home.username_text()
    assert login_modal.modal_is_closed()


def add_first_product_to_cart(driver):
    home = HomePage(driver)
    product = ProductPage(driver)

    home.open()
    title, price = home.first_product_title_and_price()
    home.click_first_product()

    product.add_to_cart()
    alert_text = product.accept_alert()

    assert "Product added" in alert_text

    return title, price


def test_01_login_valid_credentials(driver):
    # Arrange
    username, password = unique_user()
    create_account(driver, username, password)

    home = HomePage(driver)
    login_modal = LoginModal(driver)

    # Act
    home.open()
    home.open_login()
    login_modal.login(username, password)

    # Assert
    assert username in home.username_text()
    assert login_modal.modal_is_closed()


def test_02_logout(driver):
    # Arrange
    username, password = unique_user()
    create_account(driver, username, password)
    login(driver, username, password)

    home = HomePage(driver)

    # Act
    home.logout()

    # Assert
    assert home.login_link_visible()
    assert home.username_nav_is_cleared()


def test_03_contact_form_submission(driver):
    # Arrange
    home = HomePage(driver)
    contact = ContactModal(driver)
    home.open()

    # Act
    home.open_contact()
    contact.submit_message(
        email="student@example.com",
        name="Test Student",
        message="Hello, this is a test message.",
    )

    # Assert
    alert_text = contact.accept_alert()
    assert alert_text == "Thanks for the message!!"
    assert contact.no_alert_is_present()
    assert contact.modal_is_closed()


def test_04_products_list_loads(driver):
    # Arrange
    home = HomePage(driver)

    # Act
    home.open()

    # Assert
    assert home.product_count() >= 9


def test_05_product_details_page(driver):
    # Arrange
    home = HomePage(driver)
    product = ProductPage(driver)
    home.open()
    expected_title, expected_price = home.first_product_title_and_price()

    # Act
    home.click_first_product()

    # Assert
    assert "prod.html" in driver.current_url
    assert product.product_title() == expected_title
    assert expected_price.replace("$", "") in product.product_price()


def test_06_category_filter_phones(driver):
    # Arrange
    home = HomePage(driver)
    home.open()

    # Act
    home.select_phones_category()
    time.sleep(1)

    titles = home.product_titles()

    # Assert
    assert len(titles) > 0
    assert "Samsung galaxy s6" in titles
    assert "Nokia lumia 1520" in titles
    assert "Sony vaio i5" not in titles


def test_07_add_to_cart(driver):
    # Arrange
    home = HomePage(driver)
    product = ProductPage(driver)
    home.open()

    expected_title, _ = home.first_product_title_and_price()
    home.click_first_product()

    # Act
    product.add_to_cart()
    alert_text = product.accept_alert()
    home.open_cart()

    cart = CartPage(driver)
    names = cart.product_names()

    # Assert
    assert "Product added" in alert_text
    assert expected_title in names
    assert cart.row_count() == 1


def test_08_cart_page_loads(driver):
    # Arrange
    expected_title, _ = add_first_product_to_cart(driver)
    home = HomePage(driver)
    cart = CartPage(driver)

    # Act
    home.open_cart()

    # Assert
    assert expected_title in cart.product_names()


def test_09_place_order(driver):
    # Arrange
    add_first_product_to_cart(driver)

    home = HomePage(driver)
    cart = CartPage(driver)
    home.open_cart()

    # Act
    cart.place_order()
    cart.complete_order_form()
    confirmation = cart.confirmation_text()

    # Assert
    assert "Id:" in confirmation
    assert "Amount:" in confirmation
    assert "Card Number:" in confirmation

    cart.close_confirmation()


def test_10_remove_product_from_cart(driver):
    # Arrange
    product_name, _ = add_first_product_to_cart(driver)

    home = HomePage(driver)
    cart = CartPage(driver)
    home.open_cart()

    assert product_name in cart.product_names()

    # Act
    cart.delete_product(product_name)
    time.sleep(1)

    # Assert
    assert product_name not in cart.product_names()


def test_11_create_account_and_login(driver):
    # Arrange
    username, password = unique_user()

    home = HomePage(driver)
    signup = SignupModal(driver)
    login_modal = LoginModal(driver)

    # Act
    home.open()
    home.open_signup()
    signup.signup(username, password)

    alert_text = signup.accept_alert()

    home.open_login()
    login_modal.login(username, password)

    # Assert
    assert "Sign up successful" in alert_text
    assert username in home.username_text()


def test_12_pagination_next_previous(driver):
    # Arrange
    home = HomePage(driver)
    home.open()
    original_titles = home.product_titles()

    # Act
    home.click_next()
    home.wait_until_titles_change_from(original_titles)
    next_titles = home.product_titles()

    home.click_previous()
    home.wait_until_titles_change_from(next_titles)
    returned_titles = home.product_titles()

    # Assert
    # this test will fail because of the website bug where "Apple monitor" gets
    # moved from the "next" page to the "prev" page when we click on "prev"
    assert set(returned_titles) == set(original_titles)
