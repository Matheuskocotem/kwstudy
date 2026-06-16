"""Cart page keywords."""
from selenium.webdriver.common.by import By

from keywords.base_keywords import BaseKeywords
from keywords.registry import keyword
from utils.logger import setup_logger

logger = setup_logger("keywords.cart")


class CartKeywords(BaseKeywords):

    @keyword("AssertProductInCart")
    def assert_product_in_cart(self, param=None):
        """
        Assert a product name is listed in the cart.
        Param: { "product": "Sauce Labs Backpack" }
        """
        self._require_dict(param, "product")
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        names = [i.text for i in items]
        assert param["product"] in names, f"'{param['product']}' not in cart. Found: {names}"
        logger.info(f"Product in cart: {param['product']}")

    @keyword("Checkout")
    def checkout(self, param=None):
        """Click the Checkout button."""
        logger.info("Clicking Checkout")
        self.click(By.ID, "checkout")

    @keyword("ContinueShopping")
    def continue_shopping(self, param=None):
        """Click Continue Shopping to return to inventory."""
        logger.info("Continue shopping")
        self.click(By.ID, "continue-shopping")
