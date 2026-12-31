import pytest
import allure
import os
import configparser
import time
from pages.project_page import ProjectPage
from pages.task_page import TaskPage
from api.base_api import BaseApi
from api.project_api import ProjectApi
from api.board_api import BoardApi
from api.task_api import TaskApi
from test_data.data_provider import DataProvider
from faker import Faker
from pathlib import Path
from typing import Generator
from selenium import webdriver
from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver

load_dotenv()
fake = Faker("ru_RU")


@pytest.fixture(scope="session")
def browser() -> Generator[WebDriver, None, None]:
    with allure.step("Запустить браузер Chrome"):
        driver = webdriver.Chrome()
    driver.implicitly_wait(4)
    driver.maximize_window()

    yield driver
    with allure.step("Закрыть браузер Chrome"):
        driver.quit()


@pytest.fixture(scope="session")
def wait(browser: WebDriver) -> WebDriverWait:
    return WebDriverWait(browser, 10)


@pytest.fixture(scope="session")
@allure.step("Авторизация пользователя")
def authorized_page(browser: WebDriver, wait: WebDriverWait) -> WebDriver:
    """Авторизованный пользователь"""
    # Войти на страницу авторизации WEEEK
    config = configparser.ConfigParser()
    config.read(Path(__file__).parent / "conf.ini", encoding="utf-8")
    browser.get(config.get("ui", "ui_auth_url"))
    # Нажать на кнопку "Войти"
    wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a.header__button[href*='welcome']")
            )).click()
    # ввести почту (By.CSS_SELECTOR, "input[name='email']")
    wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[name='email']")
            )).send_keys(os.getenv("WEEEK_EMAIL"))
    # продолжить
    wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[.//span[normalize-space()='Продолжить']]")
                )).click()
    # ввести пароль
    wait.until(
        EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "input[name='password']")
        )).send_keys(os.getenv("WEEEK_PASSWORD"))
    # подтвердить
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[.//span[normalize-space()='Продолжить']]")
        )).click()
    wait.until(EC.url_contains("/ws/"))
    return browser


@pytest.fixture(scope="function")
def project_for_boards(
    authorized_page: WebDriver, wait: WebDriverWait
) -> Generator[dict, None, None]:
    project_page = ProjectPage(authorized_page)
    board_proj_name = f"Проект {fake.unique.word()} {time.time_ns()}"
    project_page.create_project(board_proj_name)

    # Переходим во "Все проекты" — там стабильные локаторы
    project_page.click(ProjectPage.ALL_PROJECTS_TAB)

    locator_name = (
        ProjectPage.PROJECT_NAME_BY_TEXT[0],
        ProjectPage.PROJECT_NAME_BY_TEXT[1].format(
            new_name=board_proj_name
        ),
    )
    project_page.wait_for_text(locator_name)
    project_page.click(locator_name)
    wait.until(EC.url_contains("/project/"))

    url = authorized_page.current_url
    parts = url.split("/")
    position = parts.index("project")
    board_proj_id = parts[position + 1]
    board_proj_data = {
        "name": board_proj_name,
        "id": board_proj_id,
    }

    yield board_proj_data

    try:
        project_page.click(ProjectPage.ALL_PROJECTS_TAB)
        locator_name = (
            ProjectPage.PROJECT_NAME_BY_TEXT[0],
            ProjectPage.PROJECT_NAME_BY_TEXT[1].format(
                new_name=board_proj_name
            ),
        )
        if authorized_page.find_elements(*locator_name):
            project_page.delete_project(board_proj_name)
    except Exception:
        pass


@pytest.fixture(scope="function")
def task_for_delete(
    authorized_page: WebDriver,
) -> Generator[str, None, None]:
    task_page = TaskPage(authorized_page)
    task_name = f"Задача {fake.unique.word()}"
    task_page.create_task(task_name)

    yield task_name
    try:
        if task_page.is_task_present(task_name):
            task_page.delete_task(task_name)
    except Exception:
        pass


@pytest.fixture(scope="session")
def api_client() -> BaseApi:
    base_url = os.getenv("WEEEK_API_BASE_URL")
    token = os.getenv("WEEEK_API_TOKEN")
    assert base_url, "Не задан WEEEK_API_BASE_URL в .env"
    assert token, "Не задан WEEEK_API_TOKEN в .env"
    return BaseApi(base_url=base_url, token=token)


@pytest.fixture(scope="function")
def api_project(
    api_client: BaseApi,
) -> Generator[dict, None, None]:
    """Создаёт проект через API и удаляет его после теста."""
    project_api = ProjectApi(api_client)
    base_name = DataProvider().get_project_name()
    name = f"{base_name} {fake.unique.word()}"

    response = project_api.create_project(name)
    assert response.status_code in (200, 201), (
        f"Проект не создан: {response.status_code} {response.text}"
    )
    project_id = response.json()["project"]["id"]

    yield {"id": project_id, "name": name}

    try:
        project_api.delete_project(project_id)
    except Exception:
        pass


@pytest.fixture(scope="function")
def api_board(
    api_client: BaseApi, api_project: dict
) -> Generator[dict, None, None]:
    """Создаёт доску в проекте через API и удаляет её после теста."""
    board_api = BoardApi(api_client)
    base_name = DataProvider().get_board_name()
    name = f"{base_name} {fake.unique.word()}"

    response = board_api.create_board(name, api_project["id"])
    assert response.status_code in (200, 201), (
        f"Доска не создана: {response.status_code} {response.text}"
    )
    board_id = response.json()["board"]["id"]

    yield {"id": board_id, "name": name, "project_id": api_project["id"]}

    try:
        board_api.delete_board(board_id)
    except Exception:
        pass


@pytest.fixture(scope="function")
def api_task(
    api_client: BaseApi, api_project: dict
) -> Generator[dict, None, None]:
    """Создаёт задачу в проекте через API и удаляет её после теста."""
    task_api = TaskApi(api_client)
    base_title = DataProvider().get_task_title()
    title = f"{base_title} {fake.unique.word()}"

    response = task_api.create_task(title, api_project["id"])
    assert response.status_code in (200, 201), (
        f"Задача не создана: {response.status_code} {response.text}"
    )
    task_id = response.json()["task"]["id"]

    yield {"id": task_id, "title": title, "project_id": api_project["id"]}

    try:
        task_api.delete_task(task_id)
    except Exception:
        pass
