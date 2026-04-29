# Setup instructions

Chosen language: Python

## Virtual envirnment setup
- Create a fresh python virtual env (e.g., by running `python3 -m venv .venv`)
- Install the following required packages: `pip3 install pytest selenium playwright pytest-playwright webdriver-manager`

## Ex 1
- To run all tests: `python3 -m pytest tests/selenium`
- To run a single test: `python3 -m pytest tests/selenium/test_happy_paths.py::test_12_pagination_next_previous`
    - Replace `test_12_pagination_next_previous` with the name of any selenium test you'd like to run instead
- To controll browsers: `python3 -m pytest tests/selenium --selenium-browser=chrome`
    - Other supported options: `firefox` or `all` (for both browsers, this is the default option)

>Note: if you want to re-generate my ex1 report, do the following:
> - run `pip3 install pytest-html`
> - run `python3 -m pytest tests/selenium -v --html=reports/exercise1_report.html --self-contained-html`

## Ex 2
- To run all tests: `python3 -m pytest tests/playwright`
- To run a single test: `python3 -m pytest tests/playwright/test_unhappy_paths.py::test_invalid_input_login_wrong_credentials`
    - Replace `test_invalid_input_login_wrong_credentials` with the name of any playwright test you'd like to run instead