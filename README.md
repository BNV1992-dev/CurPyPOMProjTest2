# SauceDemo Test Analysis Project

Учебный проект для анализа и автопроверок страницы входа `https://www.saucedemo.com/`.

## Что покрыто

- Позитивный сценарий:
  - Вход под `standard_user / secret_sauce`
  - Проверка перехода на страницу товаров (`Products`)
  - Выход (`Logout`)
  - Проверка возврата на страницу логина
- Негативные сценарии:
  - Неверный пароль при корректном логине
  - Пустые поля (логин и пароль не заполнены)

## Стек

- Python 3.10+
- pytest
- selenium

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest -v
```

## Структура

- `docs/test-analysis.md` — анализ задачи, сценарии, ожидаемые результаты
- `tests/test_login.py` — автотесты по заданным кейсам
- `tests/conftest.py` — фикстуры браузера и базовые настройки
