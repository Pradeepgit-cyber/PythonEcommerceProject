import time
import pytest
from  utils.driver_factory import DriverFactory
from utils.config_reader import ConfigReader
from utils.logger_util import Logger
from selenium import webdriver

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests")

@pytest.fixture
def driver(request):
    logger = Logger.get_logger()

    browser = request.config.getoption("--browser")
    logger.info(f"Launching browser: {browser}")

    driver = DriverFactory.get_driver(browser)

    config = ConfigReader.read_config()
    driver.get(config["base_url"])
    logger.info(f"Navigated to URL: {config['base_url']}")

    yield driver

    logger.info("Closing browser")
    driver.quit()