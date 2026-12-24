import unittest
import os
from unittest.mock import patch
import importjson


class TestNotesApp(unittest.TestCase):

    def setUp(self):
        """Создаём временный тестовый файл перед каждым тестом, чтобы не испортить реальные записи."""
        self.test_file = "test_users_data.json"
        importjson.FILE_NAME = self.test_file

    def tearDown(self):
        """Удаляем временный файл после завершения каждого теста."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load_data(self):
        """Проверка 1: сохранение данных в JSON и их корректная загрузка."""
        sample_data = {
            "Алексей": [{"date": "14.12.2026 10:00", "text": "Первая заметка"}]
        }
        importjson.save_data(sample_data)
        loaded_data = importjson.load_data()
        self.assertEqual(loaded_data, sample_data)

    def test_load_empty_when_no_file(self):
        """Проверка 2: если файла ещё нет, программа возвращает пустой словарь."""
        self.assertEqual(importjson.load_data(), {})

    @patch('builtins.input', side_effect=['1', 'Тестовая запись', '3'])
    def test_user_session_add_note(self, mock_input):
        """Проверка 3: имитация действий пользователя (добавление записи и выход)."""
        data = {"Иван": []}
        importjson.user_session("Иван", data)

        # Проверяем, что запись появилась у пользователя
        self.assertEqual(len(data["Иван"]), 1)
        self.assertEqual(data["Иван"][0]["text"], "Тестовая запись")

        # Проверяем, что данные сохранились на диск в файл
        saved_on_disk = importjson.load_data()
        self.assertEqual(saved_on_disk["Иван"][0]["text"], "Тестовая запись")


if __name__ == '__main__':
    unittest.main()
