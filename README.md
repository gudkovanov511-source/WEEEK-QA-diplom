# WEEEK QA Diploma

Дипломный проект по автоматизации тестирования веб-приложения WEEEK
(UI + REST API): ручное тестирование, тестовая документация,
UI- и API-автотесты на Python, отчёты Allure.

## Стек

- Python 3.14
- pytest
- selenium
- requests
- allure-pytest
- python-dotenv
- Faker
- flake8 (линтер)

## Структура проекта

- `./tests` — тесты (`tests/ui`, `tests/api`)
- `./pages` — Page Object для UI-тестов
- `./api` — API-клиент и API-объекты
- `./test_data` — тестовые данные (`test_data.json`, `DataProvider`)
- `./conftest.py` — фикстуры (`browser`, `authorized_page`,
  `project_for_boards`, `task_for_delete`, `api_client`,
  `api_project`, `api_board`, `api_task`)
- `./pytest.ini` — настройки pytest и маркеры `ui` / `api`
- `./.flake8` — настройки линтера
- `./conf.ini` — URL для UI-авторизации
- `./.env.example` — пример переменных окружения
- `./requirements.txt` — зависимости

## Подготовка окружения

1. Склонировать проект:

   ```bash
   git clone https://github.com/gudkovanov511-source/WEEEK-QA-diplom.git
   ```

2. Создать и активировать виртуальное окружение:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Установить зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Создать в корне проекта файл `.env` (по образцу `.env.example`)
   и заполнить его:

   ```env
   WEEEK_API_BASE_URL=https://api.weeek.net/public/v1
   WEEEK_API_TOKEN=...
   WEEEK_EMAIL=...
   WEEEK_PASSWORD=...
   WEEEK_WORKSPACE_ID=...
   ```

5. Проверить настройки UI-авторизации в `conf.ini`
   (URL страницы входа).

## Запуск тестов

Все тесты (UI + API):

```bash
pytest
```

Только API-тесты:

```bash
pytest -m api
```

Только UI-тесты:

```bash
pytest -m ui
```

Запуск одного файла / одного теста:

```bash
pytest tests/api/test_projects_api.py
pytest tests/ui/test_tasks_ui.py::test_create_task
```

## Allure-отчёт

Результаты пишутся в `allure-result` автоматически
(см. `addopts` в `pytest.ini`).

Сгенерировать и открыть HTML-отчёт:

```bash
allure generate allure-result -o allure-report --clean
allure open allure-report
```

Либо сразу поднять локальный сервер и открыть в браузере:

```bash
allure serve allure-result
```

## Линтер

```bash
flake8 .
```

## Примечания

- Тесты независимы от порядка выполнения: данные создаются
  и удаляются фикстурами (`function` scope).
- UI-тесты используют один браузер на сессию (`browser`,
  `authorized_page` — `session` scope).
- API-тесты не требуют браузера и работают через `requests`.
- Для запуска UI-тестов нужен Chrome и установленный chromedriver
  (Selenium Manager подтянет драйвер автоматически).

## Полезные ссылки

- [Документация проекта в Yonote](https://gudmir-01.yonote.ru/collection/diplomnaya-rabota-HO0uha4bPr)
- [Подсказка по Markdown](https://www.markdownguide.org/basic-syntax/)