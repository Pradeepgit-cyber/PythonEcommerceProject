from selenium import webdriver

class DriverFactory:

    @staticmethod
    def get_driver(browser="chrome"):

        if browser == "chrome":
            driver = webdriver.Chrome()

        elif browser == "firefox":
            driver = webdriver.Firefox()

        else:
            raise Exception("Browser not supported")

        driver.maximize_window()
        return driver