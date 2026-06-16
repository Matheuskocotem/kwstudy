"""
keyword_executor.py
===================
Discovers all keyword methods on a context's keyword groups, then runs
a single keyword by name — resolving its param tokens first.

This is the bridge between the JSON ("keyword": "Login") and the Python
method decorated with @keyword("Login").
"""
from engine.parameter_resolver import resolve_param
from utils.logger import setup_logger

logger = setup_logger("executor")


class KeywordExecutor:
    def __init__(self, context, dataset_values: dict):
        self.context = context
        self.dataset_values = dataset_values  # resolved dataset (var -> value)
        self.registry = {}                    # keyword name -> bound method
        self._discover_keywords()

    def _discover_keywords(self):
        """
        Walk every keyword group property on the context and register
        any method tagged with @keyword.
        """
        group_props = ["login", "inventory", "cart", "checkout", "common"]
        for prop in group_props:
            group = getattr(self.context, prop)
            for attr_name in dir(group):
                attr = getattr(group, attr_name)
                if callable(attr) and getattr(attr, "_is_keyword", False):
                    name = attr._keyword_name
                    if name in self.registry:
                        raise RuntimeError(f"Duplicate keyword name: {name}")
                    self.registry[name] = attr
        logger.info(f"Discovered {len(self.registry)} keywords")

    def execute(self, keyword_name: str, param):
        if keyword_name not in self.registry:
            raise RuntimeError(
                f"Unknown keyword '{keyword_name}'. "
                f"Available: {', '.join(sorted(self.registry))}"
            )
        # resolve $JIRA{} and #memory tokens before running
        resolved = resolve_param(param, self.dataset_values, self.context.memory)
        logger.info(f"→ {keyword_name}  {resolved if resolved else ''}")
        self.registry[keyword_name](resolved)
