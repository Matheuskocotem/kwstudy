"""
run.py
======
Entry point for the study project.

Usage:
  python run.py                      # runs scenarios/default_scenario.json
  python run.py login_flow           # runs scenarios/login_flow.json
  python run.py checkout_flow --headed   # show the browser window

The driver is Chrome via Selenium. webdriver-manager downloads the
matching driver automatically the first time.
"""
import json
import os
import sys

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from engine.models import Scenario
from engine.orchestrator import Orchestrator
from utils.logger import setup_logger

logger = setup_logger("run")

BASE_DIR = os.path.dirname(__file__)
SCENARIOS_DIR = os.path.join(BASE_DIR, "scenarios")


def build_driver(headed: bool):
    options = Options()
    if not headed:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def load_scenario(name: str) -> Scenario:
    path = os.path.join(SCENARIOS_DIR, name + ".json")
    with open(path, encoding="utf-8") as f:
        return Scenario.from_dict(json.load(f))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]

    scenario_name = args[0] if args else "default_scenario"
    headed = "--headed" in flags

    logger.info(f"Loading scenario: {scenario_name}  (headed={headed})")
    scenario = load_scenario(scenario_name)

    driver = build_driver(headed)
    try:
        Orchestrator(driver).run_scenario(scenario)
        logger.info("ALL TESTS PASSED ✓")
    except Exception as exc:
        logger.error(f"TEST FAILED ✗  {exc}")
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
