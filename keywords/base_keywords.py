"""
base_keywords.py
================
Base class every keyword group inherits from. Provides:
  - access to the driver and memory via the context
  - helper validators (_require_dict)
  - Selenium wait helpers shared by all keywords
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import setup_logger

logger = setup_logger("keywords")

DEFAULT_TIMEOUT = 10


class BaseKeywords:
    def __init__(self, context):
        self.context = context
        self.driver = context.driver
        self.memory = context.memory

    # ── param helpers ──────────────────────────────────────────────────────
    def _require_dict(self, param, *required_keys):
        """Ensure param is a dict and contains all required keys."""
        if not isinstance(param, dict):
            raise ValueError(
                f"This keyword needs a param dict with keys: {', '.join(required_keys)}"
            )
        missing = [k for k in required_keys if k not in param]
        if missing:
            raise ValueError(f"Missing required param key(s): {', '.join(missing)}")

    # ── selenium helpers ───────────────────────────────────────────────────
    def find(self, by, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, locator))
        )

    def click(self, by, locator, timeout=DEFAULT_TIMEOUT):
        el = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((by, locator))
        )
        el.click()
        return el

    def type_text(self, by, locator, text, timeout=DEFAULT_TIMEOUT):
        el = self.find(by, locator, timeout)
        el.clear()
        el.send_keys(text)
        return el

    def get_text(self, by, locator, timeout=DEFAULT_TIMEOUT):
        return self.find(by, locator, timeout).text
