# Setup instructions

Chosen language: Python

## Virtual envirnment setup
- Create a fresh python virtual env (e.g., by running `python3 -m venv .venv`)
- Install the following required packages: `pip3 install pytest selenium playwright pytest-playwright webdriver-manager`

## Repository layout
- `Assignment 4.pdf`: my reflection report
- `/reports`: my ex 1 report
- `/screenshots`: my ex2 screenshots
- `/tests`: selenium and playwright tests in separate sub directories
- `/pages`: my page object classes both for selenium and playwright

## Ex 1
- To run all tests: `python3 -m pytest tests/selenium`
- To run a single test: `python3 -m pytest tests/selenium/test_happy_paths.py::test_12_pagination_next_previous`
    - Replace `test_12_pagination_next_previous` with the name of any selenium test you'd like to run instead
- To controll browsers: `python3 -m pytest tests/selenium --selenium-browser=chrome`
    - Other supported options: `firefox` or `all` (for both browsers, this is the default option)

>Note: if you want to re-generate my ex1 report, do the following:
> - run `pip3 install pytest-html`
> - run `python3 -m pytest tests/selenium -v --html=reports/exercise1_report.html --self-contained-html`

>Note: expect that last 12th pagination test to fail due to the website bug discussed during the office hours. See my code comments in that test for a more detailed explanation of the bug.

## Ex 2
- All output screenshots are in the `screenshots/` folder
- To run all tests: `python3 -m pytest tests/playwright`
- To run a single test: `python3 -m pytest tests/playwright/test_unhappy_paths.py::test_invalid_input_login_wrong_credentials`
    - Replace `test_invalid_input_login_wrong_credentials` with the name of any playwright test you'd like to run instead

>Note: as per our discussion during the office hours, my current screenshots showcase the setup stage of each test (i.e., that I entered empty username & login, didn't enter credit card number, etc.) since it's impossible to capture a screenshot of the alert message itself. For the single test verifying that it's impossible to remove an item from an empty cart, the screenshot shows the page with an empty cart and no buttons to remove anything from there.
