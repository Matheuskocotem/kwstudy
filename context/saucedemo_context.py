"""
saucedemo_context.py
====================
Context for the SauceDemo practice site (https://www.saucedemo.com).
Exposes keyword groups lazily, exactly like the production SAPContext.
"""
from context.base_context import BaseContext
from keywords.login_keywords import LoginKeywords
from keywords.inventory_keywords import InventoryKeywords
from keywords.cart_keywords import CartKeywords
from keywords.checkout_keywords import CheckoutKeywords
from keywords.common_keywords import CommonKeywords


class SauceDemoContext(BaseContext):
    BASE_URL = "https://www.saucedemo.com"

    def __init__(self, driver):
        super().__init__(driver)
        self._login = None
        self._inventory = None
        self._cart = None
        self._checkout = None
        self._common = None

    @property
    def login(self) -> LoginKeywords:
        if self._login is None:
            self._login = LoginKeywords(self)
        return self._login

    @property
    def inventory(self) -> InventoryKeywords:
        if self._inventory is None:
            self._inventory = InventoryKeywords(self)
        return self._inventory

    @property
    def cart(self) -> CartKeywords:
        if self._cart is None:
            self._cart = CartKeywords(self)
        return self._cart

    @property
    def checkout(self) -> CheckoutKeywords:
        if self._checkout is None:
            self._checkout = CheckoutKeywords(self)
        return self._checkout

    @property
    def common(self) -> CommonKeywords:
        if self._common is None:
            self._common = CommonKeywords(self)
        return self._common
