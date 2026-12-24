import pytest
import allure
from typing import Generator
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver


@pytest.fixture(scope="session")
def browser() -> Generator[WebDriver, None, None]:
    with allure.step("Запустить браузер Chrome"):
        driver = webdriver.Chrome()
    driver.implicitly_wait(4)
    driver.maximize_window()

    yield driver
    with allure.step("Закрыть браузер Chrome"):
        driver.quit()
