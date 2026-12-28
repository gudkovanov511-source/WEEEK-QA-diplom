from typing import Tuple
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

Locator = Tuple[str, str]


class BasePage:

    def __init__(self, driver: WebDriver) -> None:
        self._driver = driver
        self._wait = WebDriverWait(self._driver, 10)

    def click(self, locator: Locator) -> None:
        self._wait.until(EC.element_to_be_clickable(locator)).click()

    def send_keys(self, locator: Locator, text: str) -> None:
        self._wait.until(
            EC.visibility_of_element_located(locator)).send_keys(text)

    def clear(self, locator: Locator) -> None:
        element = self._wait.until(EC.element_to_be_clickable(locator))
        element.click()
        element.send_keys(Keys.CONTROL, "a")
        element.send_keys(Keys.BACKSPACE)

    def wait_for_text(self, locator: Locator) -> None:
        self._wait.until(EC.visibility_of_element_located(locator))

    def wait_for_delete(self, locator: Locator) -> None:
        self._wait.until(EC.invisibility_of_element_located(locator))
