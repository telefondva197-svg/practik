# Quest Engine

Самостоятельный движок квестов на Python. Он не подключается к GitHub, StudyFlow или другим проектам — это отдельная папка и отдельный модуль.

## Возможности
- создание квестов и целей;
- статусы: `locked`, `available`, `active`, `completed`;
- зависимости между квестами;
- учёт прогресса по каждой цели;
- автоматическая выдача наград один раз;
- сохранение и загрузка состояния в JSON;
- пример и unit-тесты.

## Требования
Python 3.10 или новее. Внешние библиотеки не нужны.

## Запуск примера в Windows
Открой CMD или PowerShell в папке `quest_engine` и выполни:

```powershell
py -3.12 examples\demo.py
```

Если команда `py -3.12` не работает, попробуй `python examples\demo.py`.

## Проверка тестов
```powershell
python -m unittest discover -s tests -v
```

## Подключение в своём Python-коде
```python
from quest_engine import Quest, Objective, QuestEngine

engine = QuestEngine()
engine.add_quest(Quest(
    id="intro",
    title="Первое задание",
    objectives=[Objective("talk", "Поговорить с персонажем", target=1)],
    rewards={"coins": 25},
))
engine.start_quest("intro")
engine.add_progress("intro", "talk")
print(engine.inventory)  # {'coins': 25}
```

Сохранение: `engine.save("savegame.json")`  
Загрузка: `engine = QuestEngine.load("savegame.json")`
