from quest_engine import Quest, Objective, QuestEngine

engine = QuestEngine()
engine.add_quest(Quest(
    id="first_steps",
    title="Первые шаги",
    description="Освой основы приключения.",
    objectives=[Objective("collect", "Собрать 3 аптечки", target=3)],
    rewards={"coins": 50, "medkit": 1},
))

engine.start_quest("first_steps")
engine.add_progress("first_steps", "collect", 2)
print("Прогресс:", engine.get_quest("first_steps").objectives[0].progress, "/ 3")
engine.add_progress("first_steps", "collect", 1)
print("Статус:", engine.get_quest("first_steps").status.value)
print("Награды:", engine.inventory)
engine.save("savegame.json")
print("Сохранение записано в savegame.json")
