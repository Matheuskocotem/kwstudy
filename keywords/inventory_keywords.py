"""Inventory (products) page keywords."""
from selenium.webdriver.common.by import By

from keywords.base_keywords import BaseKeywords
from keywords.registry import keyword
from utils.logger import setup_logger

logger = setup_logger("keywords.inventory")


def _product_id(name: str) -> str:
    """'Sauce Labs Backpack' -> 'sauce-labs-backpack'"""
    return name.lower().replace(" ", "-")


class InventoryKeywords(BaseKeywords):

    @keyword("AddProductToCart")
    def add_product_to_cart(self, param=None):
        """
        Add a product to the cart by its name.
        Param: { "product": "Sauce Labs Backpack" }
        """
        self._require_dict(param, "product")
        pid = _product_id(param["product"])
        logger.info(f"Adding product to cart: {param['product']}")
        self.click(By.ID, f"add-to-cart-{pid}")

    @keyword("GoToCart")
    def go_to_cart(self, param=None):
        """Click the cart icon to open the cart page."""
        logger.info("Opening cart")
        self.click(By.CLASS_NAME, "shopping_cart_link")

    @keyword("AssertCartBadgeCount")
    def assert_cart_badge_count(self, param=None):
        """
        Assert the number on the cart badge.
        Param: { "count": "1" }
        """
        self._require_dict(param, "count")
        badge = self.get_text(By.CLASS_NAME, "shopping_cart_badge")
        assert badge == str(param["count"]), f"Expected badge '{param['count']}', got '{badge}'"
        logger.info(f"Cart badge shows {badge}")

    @keyword("SortProducts")
    def sort_products(self, param=None):
        """
        Sort products using the dropdown.
        Param: { "option": "Price (low to high)" }
        """
        from selenium.webdriver.support.ui import Select
        self._require_dict(param, "option")
        logger.info(f"Sorting products by: {param['option']}")
        dropdown = self.find(By.CLASS_NAME, "product_sort_container")
        Select(dropdown).select_by_visible_text(param["option"])
