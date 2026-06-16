"""Checkout flow keywords."""
from selenium.webdriver.common.by import By

from keywords.base_keywords import BaseKeywords
from keywords.registry import keyword
from utils.logger import setup_logger

logger = setup_logger("keywords.checkout")


class CheckoutKeywords(BaseKeywords):

    @keyword("FillCheckoutInfo")
    def fill_checkout_info(self, param=None):
        """
        Fill the checkout 'Your Information' form.
        Param: { "first_name": "John", "last_name": "Doe", "zip": "12345" }
        """
        self._require_dict(param, "first_name", "last_name", "zip")
        logger.info("Filling checkout info")
        self.type_text(By.ID, "first-name", param["first_name"])
        self.type_text(By.ID, "last-name", param["last_name"])
        self.type_text(By.ID, "postal-code", param["zip"])
        self.click(By.ID, "continue")

    @keyword("FinishCheckout")
    def finish_checkout(self, param=None):
        """Click Finish to complete the order."""
        logger.info("Finishing checkout")
        self.click(By.ID, "finish")

    @keyword("GetOrderConfirmation")
    def get_order_confirmation(self, param=None):
        """
        Read the confirmation header and save it to memory as 'order_confirmation'.
        This is an OUTPUT — other tests could read it via #order_confirmation.
        """
        text = self.get_text(By.CLASS_NAME, "complete-header")
        self.context.save_to_memory("order_confirmation", text)
        logger.info(f"Order confirmation: {text}")
