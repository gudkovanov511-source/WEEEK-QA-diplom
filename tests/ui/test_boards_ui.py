import pytest
from faker import Faker
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.board_page import BoardPage

fake: Faker = Faker("ru_RU")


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
    assert elements, f"Доска {board_name} не найдена после создания"
