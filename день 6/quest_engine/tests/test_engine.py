import tempfile
import unittest
from pathlib import Path
from quest_engine import Quest, Objective, QuestEngine, QuestStatus

class QuestEngineTests(unittest.TestCase):
    def test_progress_completion_and_reward(self):
        engine = QuestEngine()
        engine.add_quest(Quest("q1", "Test", objectives=[Objective("o1", "Do it", 2)], rewards={"xp": 10}))
        engine.start_quest("q1")
        engine.add_progress("q1", "o1")
        self.assertEqual(engine.get_quest("q1").status, QuestStatus.ACTIVE)
        engine.add_progress("q1", "o1")
        self.assertEqual(engine.get_quest("q1").status, QuestStatus.COMPLETED)
        self.assertEqual(engine.inventory["xp"], 10)

    def test_prerequisite_unlocks(self):
        engine = QuestEngine()
        engine.add_quest(Quest("a", "A", objectives=[Objective("o", "Finish")]))
        engine.add_quest(Quest("b", "B", prerequisites=["a"], objectives=[Objective("o", "Finish")]))
        self.assertEqual(engine.get_quest("b").status, QuestStatus.LOCKED)
        engine.start_quest("a")
        engine.add_progress("a", "o")
        self.assertEqual(engine.get_quest("b").status, QuestStatus.AVAILABLE)

    def test_save_load(self):
        engine = QuestEngine()
        engine.add_quest(Quest("a", "A", objectives=[Objective("o", "Finish")]))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "save.json"
            engine.save(path)
            restored = QuestEngine.load(path)
            self.assertEqual(restored.get_quest("a").title, "A")

if __name__ == "__main__":
    unittest.main()
