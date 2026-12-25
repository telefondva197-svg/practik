# StudyFlow

Учебное веб-приложение для управления задачами на FastAPI, SQLite и SQLAlchemy.

## Запуск в Windows
1. Распакуйте архив.
2. Откройте папку `StudyFlow`.
3. Дважды нажмите `start.bat` (или запустите его из CMD).
4. Откройте http://127.0.0.1:8000 — интерфейс, http://127.0.0.1:8000/docs — API.

Для ручного запуска:
```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Если Python 3.12 отсутствует, используйте `py -m venv .venv` вместо первой команды.

## Тесты
В новом окне CMD/PowerShell из корня проекта:
```powershell
.venv\Scripts\python.exe -m pytest -v
```

## Структура
- `app/database.py` — подключение к SQLite и сессии.
- `app/models.py` — SQLAlchemy-модель Task.
- `app/schemas.py` — Pydantic-схемы и валидация.
- `app/service.py` — бизнес-операции и статистика.
- `app/main.py` — FastAPI-маршруты.
- `app/static/` — HTML, CSS, JavaScript.
- `tests/` — автоматические тесты.

## Возможности
CRUD, фильтр по статусу и приоритету, поиск по названию, статистика, защита от пустого названия, журналирование.
Данные хранятся в `studyflow.db`, журнал — `studyflow.log` в корне проекта.
