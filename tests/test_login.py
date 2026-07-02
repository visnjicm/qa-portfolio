import pytest
from pages.login_page import LoginPage


class TestLogin:
    """
    saucedemo.com has a few built-in test accounts that make it useful
    for practicing exactly this kind of testing:
      - standard_user / secret_sauce        -> logs in successfully
      - locked_out_user / secret_sauce      -> blocked with a specific error
      - (empty) / (empty)                   -> validation error
    """

    def test_successful_login_redirects_to_inventory(self, driver, base_url):
        login_page = LoginPage(driver, base_url).load()
        login_page.login("standard_user", "secret_sauce")

        # A successful login lands on /inventory.html - checking the URL
        # is a simple, reliable way to confirm the login actually worked.
        assert "inventory.html" in driver.current_url

    @pytest.mark.parametrize(
        "username, password, expected_error_snippet",
        [
            ("locked_out_user", "secret_sauce", "locked out"),
            ("standard_user", "wrong_password", "do not match"),
            ("", "secret_sauce", "Username is required"),
            ("standard_user", "", "Password is required"),
        ],
        ids=["locked-out-account", "wrong-password", "missing-username", "missing-password"],
    )
    def test_invalid_login_shows_expected_error(
        self, driver, base_url, username, password, expected_error_snippet
    ):
        """
        One test function, four scenarios. This is the data-driven pattern:
        instead of copy-pasting four nearly-identical test functions, the
        differences (input + expected outcome) are pulled out as parameters,
        and pytest runs the same logic once per row.
        """
        login_page = LoginPage(driver, base_url).load()
        login_page.login(username, password)

        error_text = login_page.get_error_message()
        assert expected_error_snippet in error_text
        # A failed login should never leave you on the inventory page.
        assert "inventory.html" not in driver.current_url
