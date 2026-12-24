# Спецификация контрактов TaskFlow (День 2)

## 1. Модель данных: Task
| Поле      | Тип             | Обяз. | По умолчанию | Описание                    |
|-----------|-----------------|:----:|--------------|-----------------------------|
| id        | int             |  да  | —            | Уникальный, >= 0            |
| title     | str             |  да  | —            | Непустая строка             |
| priority  | Priority (1..4) |  нет | MEDIUM (2)   | Приоритет                   |
| is_done   | bool            |  нет | false        | Признак выполнения          |
| tags      | List[str]       |  нет | []           | Список строковых тегов (ДЗ) |

## 2. Контракт IStorage
- `save_all(tasks: List[Task]) -> bool`
- `load_all() -> List[Task]`
- `find_by_id(task_id: int) -> Optional[Task]`

## 3. Контракт ITaskManager (CRUD)
- `create_task(title, priority=Priority.MEDIUM, tags=None) -> Task`
- `get_task(task_id) -> Optional[Task]`
- `list_tasks() -> List[Task]`
- `filter_by_tag(tag: str) -> List[Task]`   ← ДЗ
- `update_task(task_id, patch: TaskUpdate) -> Optional[Task]`
- `delete_task(task_id) -> bool`

## 4. Ошибки
- `ValueError` / `std::invalid_argument` — при нарушении инвариантов модели.
- `None` / `std::nullopt` — если объект не найден.