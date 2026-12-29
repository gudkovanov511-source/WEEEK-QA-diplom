import allure
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class BoardPage(BasePage):
    """Страница раздела 'Доски' """
    # Переход в режим просмотра "Доски"
    VIEW_MODE_SELECTOR = (
        By.CSS_SELECTOR, '[data-test-id="view-mode-selector"]',
    )  # переключатель режима просмотра
    BOARDS_VIEW_MODE = (
        By.CSS_SELECTOR,
        '[data-test-id="view-mode-boards"]',
    )  # пункт «Доски» в поповере режимов просмотра
    # Создание доски
    BOARDS_PANEL_TOGGLE = (By.CSS_SELECTOR, "aside.Loa button",)  # стрелка-
    # -кнопка в aside (aside.Loa button)
    ADD_BOARD_BUTTON = (
        By.XPATH,
        "//button[.//span[normalize-space()='Добавить доску']]",
    )  # кнопка «Добавить доску» в развёрнутой панели досок
    BOARD_NAME_INPUT = (
        By.CSS_SELECTOR,
        'input[placeholder="Например, «Текущий спринт»"]',
    )  # поле ввода названия доски в модалке создания доски
    CREATE_BOARD_BUTTON = (
        By.XPATH,
        "//div[@role='dialog']//button[.//span[normalize-space()='Создать']]"
    )  # кнопка «Создать» в модалке создания доски

    def __init__(self, driver: WebDriver, board_proj_data: dict) -> None:
        super().__init__(driver)
        self._project_data = board_proj_data

    @allure.step("Формирование URL проекта")
    def get_project_url(self) -> str:
        """Собирает URL проекта по его ID."""
        url = self._driver.current_url
        parts = url.split("/")
        ws_index = parts.index("ws")
        ws_id = parts[ws_index + 1]
        base = f"https://app.weeek.net/ws/{ws_id}"
        project_id = self._project_data["id"]
        return f"{base}/project/{project_id}/"

    @allure.step("Создание доски")
    def create_board(self, name: str) -> None:
        """Метод создаёт доску во временном проекте"""
        # 1. Переход в проект и переключение на режим "Доски"
        self._driver.get(self.get_project_url())
        self.click(self.VIEW_MODE_SELECTOR)
        self.click(self.BOARDS_VIEW_MODE)

        # 2. Проверяем, развёрнута ли панель досок (по видимости кнопки)
        add_buttons = self._driver.find_elements(*self.ADD_BOARD_BUTTON)

        if add_buttons and add_buttons[0].is_displayed():
            add_buttons[0].click()
        else:
            self.click(self.BOARDS_PANEL_TOGGLE)
            try:
                self._wait.until(
                    EC.element_to_be_clickable(self.ADD_BOARD_BUTTON)
                ).click()
            except TimeoutException:
                raise AssertionError(
                    "Кнопка 'Добавить доску' не появилась "
                    "после разворачивания панели досок"
                ) from None

        # 3. Вводим имя так, чтобы Vue точно увидел изменение
        name_input = self._wait.until(
            EC.visibility_of_element_located(self.BOARD_NAME_INPUT)
        )
        name_input.click()
        self._driver.execute_script(
            "arguments[0].focus();"
            "arguments[0].value = arguments[1];"
            "arguments[0].dispatchEvent(new Event('input', {bubbles: true}));"
            "arguments[0].dispatchEvent("
            "new Event('change', {bubbles: true}));",
            name_input,
            name,
        )

        # 4. Ждём, пока кнопка "Создать" станет активной (без disabled)
        self._wait.until(
            lambda d: d.find_element(
                *self.CREATE_BOARD_BUTTON
            ).get_attribute("disabled") is None
        )

        # 5. Кликаем через JS, чтобы обойти перекрытие modal-container
        create_button = self._driver.find_element(
            *self.CREATE_BOARD_BUTTON
        )
        self._driver.execute_script("arguments[0].click();", create_button)

        # 6. Ждём закрытия модалки
        self._wait.until(
            EC.invisibility_of_element_located(self.BOARD_NAME_INPUT)
        )
        # 6. Ждём закрытия модалки
        self._wait.until(
            EC.invisibility_of_element_located(self.BOARD_NAME_INPUT)
        )

        # 7. Проверяем, что панель досок развёрнута
        add_buttons = self._driver.find_elements(*self.ADD_BOARD_BUTTON)
        if not add_buttons or not add_buttons[0].is_displayed():
            self.click(self.BOARDS_PANEL_TOGGLE)
            self._wait.until(
                EC.element_to_be_clickable(self.ADD_BOARD_BUTTON)
            )
