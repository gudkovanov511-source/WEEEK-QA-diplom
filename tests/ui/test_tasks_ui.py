import allure
import pytest
from faker import Faker

from pages.task_page import TaskPage

fake = Faker("ru_RU")


@allure.title("Создание задачи")
@pytest.mark.ui
def test_create_task(authorized_page):
    task_page = TaskPage(authorized_page)
    task_name = f"Задача {fake.unique.word()}"
    task_page.create_task(task_name)