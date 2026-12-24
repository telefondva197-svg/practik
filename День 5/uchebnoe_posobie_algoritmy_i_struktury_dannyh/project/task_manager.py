import heapq


class Task:
    def __init__(self, task_id, title, priority, status="pending"):
        self.id = task_id
        self.title = title
        self.priority = priority
        self.status = status


class TaskManager:
    def __init__(self):
        self.tasks_by_id = {}
        self.heap = []
        self.history = []
        self.counter = 0

    def add_task(self, task_id, title, priority):
        if task_id in self.tasks_by_id:
            return False, "Ошибка: задача с таким id уже существует."
        if not title or not title.strip():
            return False, "Ошибка: название задачи не может быть пустым."
        task = Task(task_id, title.strip(), priority, "pending")
        self.tasks_by_id[task_id] = task
        heapq.heappush(self.heap, (-priority, self.counter, task_id))
        self.counter += 1
        return True, "Задача добавлена."

    def find_by_id(self, task_id):
        return self.tasks_by_id.get(task_id)

    def pop_next(self):
        while self.heap:
            _, _, task_id = heapq.heappop(self.heap)
            task = self.tasks_by_id.get(task_id)
            if task is not None and task.status == "pending":
                task.status = "done"
                self.history.append(task)
                return task
        return None


def main():
    manager = TaskManager()
    while True:
        print("\n=== Диспетчер задач ===")
        print("1. Добавить задачу | 2. Найти по id | 3. Выполнить приоритетную | 4. История | 0. Выход")
        cmd = input("Выбор: ").strip()

        if cmd == "1":
            try:
                task_id = int(input("ID: ").strip())
                title = input("Название: ").strip()
                priority = int(input("Приоритет (число): ").strip())
            except ValueError:
                print("Ошибка: ID и приоритет должны быть целыми числами.")
                continue
            ok, msg = manager.add_task(task_id, title, priority)
            print(msg)

        elif cmd == "2":
            try:
                task_id = int(input("ID для поиска: ").strip())
            except ValueError:
                print("Ошибка: ID должен быть целым числом.")
                continue
            task = manager.find_by_id(task_id)
            if task is None:
                print("Задача не найдена.")
            else:
                print(f"[{task.id}] {task.title} | приоритет: {task.priority} | статус: {task.status}")

        elif cmd == "3":
            task = manager.pop_next()
            if task is None:
                print("Очередь задач пуста.")
            else:
                print(f"Выполнена задача [{task.id}] {task.title} (приоритет {task.priority})")

        elif cmd == "4":
            if not manager.history:
                print("История пуста.")
            for t in manager.history:
                print(f"[{t.id}] {t.title} | приоритет: {t.priority} | статус: {t.status}")

        elif cmd == "0":
            break
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
