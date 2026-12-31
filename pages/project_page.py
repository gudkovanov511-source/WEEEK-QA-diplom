import allure
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC


class ProjectPage(BasePage):
    """Страница раздела 'Проекты'"""
    # Создание проекта
    ADD_PROJECT_BUTTON = (
        By.CSS_SELECTOR, '[data-test-id="sidebar-projects-add"]')
    NEW_PROJECT_ITEM = (
        By.CSS_SELECTOR,
        'button[data-test-id="context-menu-item-create-project"]',
    )
    PROJECT_NAME_INPUT = (
        By.CSS_SELECTOR,
        'input[placeholder="Введите название"]',
    )
    CREATE_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='dialog']//button["
        ".//span[normalize-space()='Создать']]",
    )
    # Переименование проекта
    ALL_PROJECTS_TAB = (
        By.CSS_SELECTOR, '[data-test-id="sidebar-all-projects"]')
    THREE_DOTS_BUTTON = (
        By.XPATH,
        "//a[.//div[contains(@class, 'projects-list-nav-project__name') "
        "and normalize-space()='{name}']]//button"
    )
    RENAME_PROJECT_ITEM = (
        By.CSS_SELECTOR,
        'button[data-test-id="context-menu-item-rename"]',
    )
    PROJECT_NAME_INPUT = (
        By.CSS_SELECTOR,
        'input[placeholder="Введите название"]',
    )
    SAVE_RENAME_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='dialog']//button["
        ".//span[normalize-space()='Сохранить']]",
    )
    PROJECT_NAME_BY_TEXT = (
        By.XPATH,
        "//div[contains(@class, 'projects-list-nav-project__name')"
        " and normalize-space()='{new_name}']"
    )
    # Удаление проекта
    DELETE_PROJECT_ITEM = (
        By.CSS_SELECTOR,
        'button[data-test-id="context-menu-item-delete"]',
    )
    CONFIRM_DELETE_PROJECT_BUTTON = (
        By.XPATH,
        "//div[@role='dialog']//button["
        ".//span[normalize-space()='Да']]",
    )

    def __init__(self, driver: WebDriver) -> None:
        super().__init__(driver)

    @allure.step("Получение списка имён проектов")
    def get_names_projects(self) -> list[str]:
        names = self._driver.find_elements(
            By.CSS_SELECTOR, ".projects-list-nav-project__name")
        return [element.text for element in names]

    @allure.step("Создание проекта")
    def create_project(self, name: str) -> None:
        """Создание проекта"""
        self.click(self.ADD_PROJECT_BUTTON)
        self.click(self.NEW_PROJECT_ITEM)
        self.send_keys(self.PROJECT_NAME_INPUT, name)
        self.click(self.CREATE_PROJECT_BUTTON)

    @allure.step("Переименование проекта {new_name}")
    def rename_project(self, current_name: str, new_name: str) -> None:
        """Переименовывает проект через меню "Все проекты"
           и сохраняет изменения."""
        self.click(self.ALL_PROJECTS_TAB)
        locator = (
            self.THREE_DOTS_BUTTON[0],
            self.THREE_DOTS_BUTTON[1].format(name=current_name),
        )
        self.click(locator)
        self.click(self.RENAME_PROJECT_ITEM)
        self.clear(self.PROJECT_NAME_INPUT)
        self.send_keys(self.PROJECT_NAME_INPUT, new_name)
        self.click(self.SAVE_RENAME_PROJECT_BUTTON)
        locator = (
            self.PROJECT_NAME_BY_TEXT[0],
            self.PROJECT_NAME_BY_TEXT[1].format(new_name=new_name),
        )
        self.wait_for_text(locator)

    @allure.step("Удаление проекта {name}")
    def delete_project(self, name: str) -> None:
        self.click(self.ALL_PROJECTS_TAB)
        locator_name = (
            self.PROJECT_NAME_BY_TEXT[0],
            self.PROJECT_NAME_BY_TEXT[1].format(new_name=name),
        )
        self.wait_for_text(locator_name)
        element = self._driver.find_element(*locator_name)

        locator_dots = (
            self.THREE_DOTS_BUTTON[0],
            self.THREE_DOTS_BUTTON[1].format(name=name),
        )
        self.click(locator_dots)
        self.click(self.DELETE_PROJECT_ITEM)
        self.click(self.CONFIRM_DELETE_PROJECT_BUTTON)

        # Ждём, пока удалённый элемент исчезнет из DOM
        self._wait.until(EC.staleness_of(element))
