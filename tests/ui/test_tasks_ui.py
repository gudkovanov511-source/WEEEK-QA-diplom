import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from pages.task_page import TaskPage


@allure.story("Задачи")
@allure.title("Создание задачи")
@pytest.mark.ui
def test_create_task(
    authorized_page: WebDriver, task_for_delete: str
) -> None:
    """Проверяет, что созданная задача появляется на странице."""
    task_page = TaskPage(authorized_page)
    assert task_page.is_task_present(task_for_delete), (
        f"Задача {task_for_delete} не найдена после создания"
    )


@allure.story("Задачи")
@allure.title("Удаление задачи")
@pytest.mark.ui
def test_delete_task(
    authorized_page: WebDriver, task_for_delete: str
) -> None:
    """Проверяет, что задача удаляется и исчезает со страницы."""
    task_page = TaskPage(authorized_page)
    task_page.delete_task(task_for_delete)
    assert not task_page.is_task_present(task_for_delete), (
        f"Задача {task_for_delete} всё ещё на странице после удаления"
    )
