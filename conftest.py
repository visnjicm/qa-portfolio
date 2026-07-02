import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """
    Creates a fresh Chrome WebDriver for each test, then quits it after.
    Runs headless automatically when CI=true (set by GitHub Actions),
    but opens a visible browser window when you run tests locally
    so you can actually watch what's happening.
    """
    options = Options()

    if os.environ.get("CI") == "true":
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    options.add_argument("--window-size=1400,1000")

    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(5)  # small implicit wait as a safety net alongside explicit waits

    yield drv

    drv.quit()


@pytest.fixture
def base_url():
    return "https://www.saucedemo.com/"
