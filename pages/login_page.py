from selenium.webdriver.common.by import By
from utils.logger_util import Logger

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.logger = Logger.get_logger()

    username = (By.ID, "user-name")
    password = (By.ID, "password")
    login_btn = (By.ID, "login-button")

    def login(self, username, password):
        self.logger.info("Entering username")
        self.driver.find_element(*self.username).send_keys(username)

        self.logger.info("Entering password")
        self.driver.find_element(*self.password).send_keys(password)

        self.logger.info("Clicking login button")
        self.driver.find_element(*self.login_btn).click()