import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from pages.task_page import TaskPage


@allure.epic("Weeek UI")
@allure.feature("Управление задачами")
@allure.story("Создание задачи")
@allure.title("Создание новой задачи на странице «Все задачи»")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_create_task(
    authorized_page: WebDriver, task_for_delete: str
) -> None:
    """Проверяет, что созданная задача появляется на странице."""
    task_page = TaskPage(authorized_page)

    with allure.step(
        f"Задача {task_for_delete} создана и найдена в рабочем пространстве"
            ):
        assert task_page.is_task_present(task_for_delete), (
            f"Задача {task_for_delete} не найдена после создания"
            )


@allure.epic("Weeek UI")
@allure.feature("Управление задачами")
@allure.story("Удаление задачи")
@allure.title("Удаление задачи и проверка её исчезновения со страницы")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_delete_task(
    authorized_page: WebDriver, task_for_delete: str
) -> None:
    """Проверяет, что задача удаляется и исчезает со страницы."""
    task_page = TaskPage(authorized_page)
    task_page.delete_task(task_for_delete)

    with allure.step(
            f"Задача {task_for_delete} удалена из рабочего пространства"):
        assert not task_page.is_task_present(task_for_delete), (
            f"Задача {task_for_delete} всё ещё на странице после удаления"
        )
