from pages.login_page import LoginPage
from utils.config_reader import ConfigReader

def test_login(driver):
    config = ConfigReader.read_config()

    login_page = LoginPage(driver)
    login_page.login(config["username"], config["password"])

    assert "inventory" in driver.current_url
    print("Login assertion passed successfully.")
