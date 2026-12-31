import pytest
import allure
from faker import Faker
from pages.project_page import ProjectPage
from selenium.webdriver.support.wait import WebDriverWait

fake = Faker("ru_RU")


@allure.epic("Weeek UI")
@allure.feature("Управление проектами")
@allure.story("Переименование проекта")
@allure.title("Переименование временного проекта и проверка списка")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_rename_project(authorized_page, project_for_boards):
    """Переименование временного проекта и проверка результата."""
    proj = ProjectPage(authorized_page)
    old_name = project_for_boards["name"]
    new_name = f"Проект {fake.unique.word()} (изменён)"

    proj.rename_project(old_name, new_name)

    with allure.step("Получить список проектов после переименования"):
        names = proj.get_names_projects()
    with allure.step(f"Проверить, что проект {new_name} появился в списке"):
        assert new_name in names, f"Проект {new_name} не найден после"
        " переименования"
    with allure.step(f"Проверить, что проекта {old_name} больше нет в списке"):
        assert old_name not in names, f"Старое имя {old_name} осталось"
        " в списке"

    # Убираем проект по новому имени, чтобы не оставлять мусор
    proj.delete_project(new_name)


@allure.epic("Weeek UI")
@allure.feature("Управление проектами")
@allure.story("Удаление проекта")
@allure.title("Удаление временного проекта и проверка его отсутствия")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_delete_project(authorized_page, project_for_boards):
    proj = ProjectPage(authorized_page)
    name = project_for_boards["name"]
    proj.delete_project(name)
    wait = WebDriverWait(authorized_page, 10)
    wait.until(lambda d: name not in proj.get_names_projects())

    with allure.step(f"Проверить, что проекта {name} больше нет в списке"):
        assert name not in proj.get_names_projects()
