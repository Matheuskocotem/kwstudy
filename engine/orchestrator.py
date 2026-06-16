"""
orchestrator.py
===============
Runs a scenario end to end:
  1. Loads each test case referenced by the scenario.
  2. Resolves its dataset block (simulating the Jira Dataset fetch).
  3. Builds the context + executor.
  4. Runs every step's keywords in order.

Memory is shared across tests in the same scenario, so an Output from
test A is available as an Input (#token) in test B — just like the real E2E.
"""
import json
import os

from engine.models import TestCase, Scenario
from engine.parameter_resolver import resolve_dataset_block
from engine.keyword_executor import KeywordExecutor
from context.saucedemo_context import SauceDemoContext
from utils.logger import setup_logger

logger = setup_logger("orchestrator")

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
TEST_CASES_DIR = os.path.join(BASE_DIR, "test_cases")
DATASET_FILE = os.path.join(BASE_DIR, "config", "jira_dataset.json")


def _load_jira_dataset() -> dict:
    """
    Simulates fetching the Dataset from Jira/Xray.
    In the real project this is a GraphQL call; here it's a local JSON file
    keyed by jira_id.
    """
    if not os.path.exists(DATASET_FILE):
        return {}
    with open(DATASET_FILE, encoding="utf-8") as f:
        return json.load(f)


def _load_test_case(jira_id: str) -> TestCase:
    filename = jira_id.lower().replace("-", "_") + "_case.json"
    path = os.path.join(TEST_CASES_DIR, filename)
    with open(path, encoding="utf-8") as f:
        return TestCase.from_dict(json.load(f))


class Orchestrator:
    def __init__(self, driver):
        self.driver = driver
        self.context = SauceDemoContext(driver)  # shared context = shared memory
        self.jira_dataset = _load_jira_dataset()

    def run_scenario(self, scenario: Scenario):
        logger.info(f"=== SCENARIO {scenario.plan_id}: {scenario.name} ===")
        for jira_id in scenario.tests:
            self._run_test(jira_id)
        logger.info("=== SCENARIO COMPLETE ===")

    def _run_test(self, jira_id: str):
        logger.info(f"--- Running test {jira_id} ---")
        test = _load_test_case(jira_id)

        # resolve the dataset block using the 'Jira' values for this test
        jira_values = self.jira_dataset.get(jira_id, {})
        dataset_values = resolve_dataset_block(test.dataset, jira_values)
        if dataset_values:
            logger.info(f"Dataset resolved: {dataset_values}")

        executor = KeywordExecutor(self.context, dataset_values)

        for step in test.steps:
            logger.info(f"[{jira_id}] Step {step.step}")
            for kw in step.keywords:
                executor.execute(kw.keyword, kw.param)
