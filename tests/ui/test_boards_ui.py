import pytest
import allure
from faker import Faker
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.board_page import BoardPage

fake: Faker = Faker("ru_RU")


@allure.epic("Weeek UI")
@allure.feature("Управление досками")
@allure.story("Создание доски")
@allure.title("Создание новой доски в проекте через веб-интерфейс")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_create_board(
    authorized_page: WebDriver, project_for_boards: dict
) -> None:
    """Создание доски во временном проекте и проверка её появления."""
    board_page = BoardPage(authorized_page, project_for_boards)
    board_name: str = f"Доска {fake.unique.word()}"

    board_page.create_board(board_name)

    authorized_page.refresh()

    wait = WebDriverWait(authorized_page, 15)
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH,
             f"//*[contains(normalize-space(), '{board_name}')]")
        )
    )
    elements = authorized_page.find_elements(
        By.XPATH,
        f"//*[contains(normalize-space(), '{board_name}')]"
    )

    with allure.step(f"Доска {board_name} создана и появилась в проекте"):
        assert elements, f"Доска {board_name} не найдена после создания"
