"""
base_context.py
===============
A context holds shared state for a running test:
  - the Selenium driver
  - the memory dict (Input/Output values)
  - lazy-loaded keyword groups

This mirrors the production context pattern, simplified.
"""
from utils.logger import setup_logger

logger = setup_logger("context")


class BaseContext:
    def __init__(self, driver):
        self.driver = driver
        self.memory = {}        # shared memory for Input/Output tokens
        self._keyword_groups = {}

    def save_to_memory(self, key: str, value):
        logger.info(f"memory.set  {key} = {value}")
        self.memory[key] = value

    def get_from_memory(self, key: str):
        return self.memory.get(key)
