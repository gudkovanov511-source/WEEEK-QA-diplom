import allure
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver


class TaskPage(BasePage):
    """Страница раздела 'Задачи'"""

    ALL_TASKS_TAB = (
        By.CSS_SELECTOR, '[data-test-id="sidebar-all-tasks"]'
    )
    ADD_TASK_TRIGGER = (
        By.CSS_SELECTOR, '.task-creating__trigger'
    )
    ADD_TASK_INPUT = (
        By.CSS_SELECTOR, 'textarea[data-test-id="calendar-add-task"]'
    )
    TASK_CARD_BY_NAME = (
        By.XPATH,
        "//a[@data-test-id='calendar-task']"
        "[.//div[normalize-space()='{name}']]",
    )
    TASK_MENU_BUTTON = (By.CSS_SELECTOR, "button.menu__icon")
    DELETE_TASK_ITEM = (
        By.XPATH,
        "//button[contains(@class, 'trash') "
        "and normalize-space()='Удалить']",
    )
    CONFIRM_DELETE_TASK_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'modal__button') "
        "and .//span[normalize-space()='Да']]",
    )

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    @allure.step("Создание задачи {name}")
    def create_task(self, name: str) -> None:
        """Создаёт задачу на странице «Все задачи»."""
        self.click(self.ALL_TASKS_TAB)

        inputs = self._driver.find_elements(*self.ADD_TASK_INPUT)

        if inputs and inputs[0].is_displayed():
            self.click(self.ADD_TASK_INPUT)
        else:
            self.click(self.ADD_TASK_TRIGGER)
            self.click(self.ADD_TASK_INPUT)

        self.send_keys(self.ADD_TASK_INPUT, name)
        self._driver.find_element(
            *self.ADD_TASK_INPUT
        ).send_keys(Keys.ENTER)

        locator_card = (
            self.TASK_CARD_BY_NAME[0],
            self.TASK_CARD_BY_NAME[1].format(name=name),
        )
        self.wait_for_text(locator_card)

    @allure.step("Удаление задачи {name}")
    def delete_task(self, name: str) -> None:
        """Удаляет задачу на странице «Все задачи»."""
        self.click(self.ALL_TASKS_TAB)

        locator_card = (
            self.TASK_CARD_BY_NAME[0],
            self.TASK_CARD_BY_NAME[1].format(name=name),
        )
        self.wait_for_text(locator_card)
        self.click(locator_card)
        self.click(self.TASK_MENU_BUTTON)
        self.click(self.DELETE_TASK_ITEM)
        self.click(self.CONFIRM_DELETE_TASK_BUTTON)
        self.wait_for_delete(locator_card)

    def is_task_present(self, name: str) -> bool:
        """Проверяет, есть ли карточка задачи с таким именем на странице."""
        locator_card = (
            self.TASK_CARD_BY_NAME[0],
            self.TASK_CARD_BY_NAME[1].format(name=name),
        )
        cards = self._driver.find_elements(*locator_card)
        return bool(cards) and cards[0].is_displayed()
