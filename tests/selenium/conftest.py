import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager


def pytest_addoption(parser):
    parser.addoption(
        "--selenium-browser",
        action="store",
        default="all",
        help="Choose browser: chrome, firefox, or all",
    )


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    selected = request.config.getoption("--selenium-browser")

    if selected != "all" and request.param != selected:
        pytest.skip(f"Skipping {request.param}")

    browser = request.param

    if browser == "chrome":
        options = webdriver.ChromeOptions()
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options,
        )
    elif browser == "firefox":
        options = webdriver.FirefoxOptions()
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options,
        )
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.set_window_size(1400, 1000)
    driver.implicitly_wait(2)

    yield driver

    driver.quit()
