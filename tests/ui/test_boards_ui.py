import pytest
from faker import Faker
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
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

    assert authorized_page.find_elements(
        By.XPATH, f"//*[normalize-space()='{board_name}']"
    ), f"Доска {board_name} не найдена после создания"
