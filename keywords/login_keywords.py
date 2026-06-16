"""Login page keywords."""
from selenium.webdriver.common.by import By

from keywords.base_keywords import BaseKeywords
from keywords.registry import keyword
from utils.logger import setup_logger

logger = setup_logger("keywords.login")


class LoginKeywords(BaseKeywords):

    @keyword("Login")
    def login(self, param=None):
        """
        Log in to SauceDemo.
        Param: { "username": "standard_user", "password": "secret_sauce" }
        """
        self._require_dict(param, "username", "password")
        logger.info(f"Logging in as {param['username']}")
        self.type_text(By.ID, "user-name", param["username"])
        self.type_text(By.ID, "password", param["password"])
        self.click(By.ID, "login-button")

    @keyword("AssertLoginError")
    def assert_login_error(self, param=None):
        """
        Assert that a login error message is shown.
        Param: { "message": "Username and password do not match" }
        """
        self._require_dict(param, "message")
        error = self.get_text(By.CSS_SELECTOR, "[data-test='error']")
        assert param["message"] in error, f"Expected error '{param['message']}', got '{error}'"
        logger.info("Login error shown as expected")
