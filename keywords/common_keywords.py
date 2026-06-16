"""Common keywords usable across any page (navigation, assertions)."""
from selenium.webdriver.common.by import By

from keywords.base_keywords import BaseKeywords
from keywords.registry import keyword
from utils.logger import setup_logger

logger = setup_logger("keywords.common")


class CommonKeywords(BaseKeywords):

    @keyword("OpenSite")
    def open_site(self, param=None):
        """Navigate to the SauceDemo base URL."""
        url = self.context.BASE_URL
        logger.info(f"Opening site: {url}")
        self.driver.get(url)

    @keyword("AssertUrlContains")
    def assert_url_contains(self, param=None):
        """
        Assert the current URL contains a given fragment.
        Param: { "fragment": "inventory" }
        """
        self._require_dict(param, "fragment")
        fragment = param["fragment"]
        current = self.driver.current_url
        assert fragment in current, f"Expected URL to contain '{fragment}', got '{current}'"
        logger.info(f"URL OK — contains '{fragment}'")

    @keyword("AssertTextVisible")
    def assert_text_visible(self, param=None):
        """
        Assert a piece of text is present on the page.
        Param: { "text": "Thank you for your order!" }
        """
        self._require_dict(param, "text")
        text = param["text"]
        body = self.driver.find_element(By.TAG_NAME, "body").text
        assert text in body, f"Expected to find text '{text}' on the page."
        logger.info(f"Text found: '{text}'")
