"""
models.py
=========
Validation models for test cases. Kept dependency-free (plain dataclasses)
so the study project runs with minimal setup.

A TestCase has:
  - jira_id : an identifier (e.g. "SAUCE-1")
  - context : which context/site to use (e.g. "saucedemo")
  - dataset : optional map of variables (the new data architecture)
  - steps   : ordered list of steps, each with one or more keywords
"""
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class KeywordCall:
    keyword: str
    param: Optional[Dict[str, Any]] = None


@dataclass
class Step:
    step: int
    keywords: List[KeywordCall]


@dataclass
class TestCase:
    jira_id: str
    context: str
    steps: List[Step]
    dataset: Optional[Dict[str, str]] = None

    @staticmethod
    def from_dict(data: dict) -> "TestCase":
        if "jira_id" not in data:
            raise ValueError("Test case missing 'jira_id'")
        if "context" not in data:
            raise ValueError("Test case missing 'context'")
        if "steps" not in data or not isinstance(data["steps"], list):
            raise ValueError("Test case missing 'steps' list")

        steps = []
        for raw_step in data["steps"]:
            kws = [
                KeywordCall(keyword=k["keyword"], param=k.get("param"))
                for k in raw_step["keywords"]
            ]
            steps.append(Step(step=raw_step["step"], keywords=kws))

        return TestCase(
            jira_id=data["jira_id"],
            context=data["context"],
            steps=steps,
            dataset=data.get("dataset"),
        )


@dataclass
class Scenario:
    """A scenario groups multiple test cases into one runnable plan."""
    plan_id: str
    name: str
    tests: List[str] = field(default_factory=list)

    @staticmethod
    def from_dict(data: dict) -> "Scenario":
        return Scenario(
            plan_id=data["plan_id"],
            name=data.get("name", ""),
            tests=data.get("tests", []),
        )
