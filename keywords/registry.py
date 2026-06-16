"""
registry.py
===========
The @keyword decorator marks a method as a runnable test keyword.

This mirrors the production project: each keyword method is tagged with
metadata (_is_keyword, _keyword_name) so the engine can discover it
dynamically and map a JSON step to the right Python method.
"""
from functools import wraps


def keyword(name: str):
    """
    Mark a method as a test keyword.

    Args:
        name: The identifier used in the test case JSON to call this keyword.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)

        wrapper._is_keyword = True
        wrapper._keyword_name = name
        return wrapper

    return decorator
