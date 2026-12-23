# yougile-autotests

Автотесты для веб-приложения YouGile (API + UI).

## Стек

- Python 3.10+
- pytest
- Requests (API)
- Selenium (UI)
- Allure (отчёты)

## Структура

- `api/` — API-клиент
- `config/` — настройки (`.env`, `settings.py`)
- `ui/` — Page Object (LoginPage, ProjectsPage)
- `tests_ui/` — 5 UI-автотестов
- `tests_api/` — 5 API-автотестов
- `conftest.py` — фикстуры
- `pytest.ini` — настройки запуска

## Установка

1. Клонируйте репозиторий:
```bash
git clone <url>
cd yougile-autotests