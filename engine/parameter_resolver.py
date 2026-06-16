"""
parameter_resolver.py
=====================
Resolves token values in a keyword's param BEFORE the keyword runs.
This is a teaching version of the production resolver.

Two kinds of tokens are supported (the "new data architecture"):

  $JIRA{name}  -> Dataset value. Looked up in the test's `dataset` block.
  #name        -> Memory value. Looked up in shared memory (Input/Output).
  #today       -> Special token. Generated at runtime (a date).

Anything that is NOT a token is passed through unchanged (Test Constant).
This keeps old test cases working without changes (backwards compatible).
"""
import re
from datetime import datetime, timedelta

JIRA_PATTERN = re.compile(r"^\$JIRA\{([a-z0-9_]+)\}$")
MEMORY_PATTERN = re.compile(r"^#([a-z0-9_]+)$")
SPECIAL_TOKENS = {
    "today": lambda: datetime.now().strftime("%Y-%m-%d"),
    "tomorrow": lambda: (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d"),
    "yesterday": lambda: (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d"),
    "timestamp": lambda: datetime.now().strftime("%Y%m%d_%H%M%S"),
}


def resolve_value(value, dataset: dict, memory: dict):
    """Resolve a single value. Non-strings and non-tokens pass through."""
    if not isinstance(value, str):
        return value

    # Special tokens first (#today etc.)
    mem_match = MEMORY_PATTERN.match(value)
    if mem_match:
        name = mem_match.group(1)
        if name in SPECIAL_TOKENS:
            return SPECIAL_TOKENS[name]()
        # otherwise it's a memory lookup (Input/Output)
        if name in memory:
            return memory[name]
        raise KeyError(f"Memory token '#{name}' not found in memory.")

    # Dataset token ($JIRA{name})
    jira_match = JIRA_PATTERN.match(value)
    if jira_match:
        name = jira_match.group(1)
        if dataset and name in dataset:
            return dataset[name]
        raise KeyError(f"Dataset token '$JIRA{{{name}}}' not found in dataset block.")

    # Plain literal (Test Constant) -> unchanged
    return value


def resolve_param(param, dataset: dict, memory: dict):
    """Resolve every value in a keyword's param dict."""
    if param is None:
        return None
    return {k: resolve_value(v, dataset, memory) for k, v in param.items()}


def resolve_dataset_block(dataset: dict, jira_values: dict):
    """
    Turn a dataset declaration block into concrete values.

    The block looks like:  { "username": "$JIRA{username}" }
    jira_values is what we 'fetched from Jira': { "username": "standard_user" }

    Returns: { "username": "standard_user" }
    For the study project, jira_values comes from a local JSON file
    (simulating the real Xray Dataset).
    """
    if not dataset:
        return {}

    resolved = {}
    for var_name, source in dataset.items():
        match = JIRA_PATTERN.match(source) if isinstance(source, str) else None
        if match:
            jira_key = match.group(1)
            if jira_key not in jira_values:
                raise KeyError(
                    f"Dataset variable '{var_name}' points to $JIRA{{{jira_key}}} "
                    f"but '{jira_key}' was not found in the Jira dataset source."
                )
            resolved[var_name] = jira_values[jira_key]
        else:
            # literal default value in the dataset block
            resolved[var_name] = source
    return resolved
