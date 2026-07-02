from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    """
    Page Object for saucedemo.com's login page.

    The pattern here: locators and low-level Selenium calls live in this
    class. Test files never touch a `find_element` call directly - they
    only call methods like `login()`. That way if SauceDemo changes their
    HTML, you fix it in one place instead of in every test.
    """

    # ---- Locators ----
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, 10)

    def load(self):
        self.driver.get(self.base_url)
        return self

    def login(self, username: str, password: str):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT)).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        return self

    def get_error_message(self) -> str:
        element = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
        return element.text

    def is_login_button_visible(self) -> bool:
        return self.driver.find_element(*self.LOGIN_BUTTON).is_displayed()
