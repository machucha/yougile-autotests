# yougile-autotests

Автотесты для веб-приложения YouGile (API + UI).

## Стек

-   Python 3.10+
-   pytest
-   Requests (API)
-   Selenium (UI)
-   Allure (отчёты)

## Структура проекта

-   `api/` --- API-клиент
-   `config/` --- настройки (`.env`, `settings.py`)
-   `ui/` --- Page Object (`LoginPage`, `ProjectsPage`)
-   `tests_ui/` --- 5 UI-автотестов
-   `tests_api/` --- 5 API-автотестов
-   `postman/` --- Postman-коллекция
-   `docs/` --- подтверждение прогонов (скриншоты и логи)
-   `conftest.py` --- фикстуры (драйвер, API-клиент, `cleanup_project`)
-   `pytest.ini` --- настройки запуска и маркеры

## Установка

### 1. Клонирование репозитория

``` bash
git clone <url>
cd yougile-autotests
```

### 2. Создание виртуального окружения

``` bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3. Установка зависимостей

``` bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Скопируйте `.env.example` в `.env`.

``` bash
# Linux / macOS
cp .env.example .env

# Windows (PowerShell)
Copy-Item .env.example .env
```

Заполните переменные в файле `.env`:

``` env
YOUGILE_API_URL=https://yougile.com/api-v2
YOUGILE_LOGIN=your_email@example.com
YOUGILE_PASSWORD=your_password
YOUGILE_COMPANY_ID=your_company_id
YOUGILE_UI_URL=https://yougile.com
```

Файл `.env` не должен попадать в репозиторий --- добавьте его в
`.gitignore`.

## Переменные окружения

  ------------------------------------------------------------------------------
  Переменная              Описание                Пример
  ----------------------- ----------------------- ------------------------------
  `YOUGILE_API_URL`       Базовый URL API         `https://yougile.com/api-v2`

  `YOUGILE_LOGIN`         Email аккаунта YouGile  `your_email@example.com`

  `YOUGILE_PASSWORD`      Пароль аккаунта         `your_password`

  `YOUGILE_COMPANY_ID`    ID компании (UUID)      `e69690a8-...`

  `YOUGILE_UI_URL`        Базовый URL             `https://yougile.com`
                          веб-интерфейса          
  ------------------------------------------------------------------------------

## Запуск тестов

### Все тесты

``` bash
pytest -v
```

### Только UI-тесты

``` bash
pytest -m "ui" -v
```

### Только API-тесты

``` bash
pytest -m "api" -v
```

### Формирование отчёта Allure

``` bash
pytest -m "ui" -v --alluredir=allure-results
pytest -m "api" -v --alluredir=allure-results
allure serve allure-results
```

## Результаты прогонов

### UI-тесты

Команда запуска:

``` bash
pytest -m "ui" -v
```

Результат: **5 passed, 5 deselected**.

Подтверждение: `docs/ui-tests-passed.png`.

### API-тесты

Команда запуска:

``` bash
pytest -m "api" -v
```

Результат: **5 passed, 5 deselected**.

Подтверждение: `docs/api-tests-passed.png`.

## Postman-коллекция

Коллекция запросов находится в файле:

`Дипломная работа YouGile.postman_collection`

Переменные окружения Postman:

-   `base_url` --- `https://yougile.com/api-v2/`
-   `token` --- заполняется вручную или через запрос получения ключа.

## Документация

-   **Yonote:**
    `https://kaminsky-study.yonote.ru/doc/otchyot-o-testirovanii-TQv6w6k1QX`{=html}
-   **TestIT:** `https://team-cc0h.testit.software/projects/1/tests?isolatedSection=23b8b1b9-ddef-471c-8ee1-98bc9c7ca5ce`{=html}
