#include <iostream>
#include <limits>
#include <queue>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

struct Task {
    int id;
    string title;
    int priority;
    string status;
};

struct HeapItem {
    int priority;
    int order;
    int id;

    bool operator<(const HeapItem& other) const {
        if (priority != other.priority) {
            return priority < other.priority;
        }
        return order > other.order;
    }
};

class TaskManager {
private:
    unordered_map<int, Task> tasksById;
    priority_queue<HeapItem> heap;
    vector<Task> history;
    int counter = 0;

public:
    bool addTask(int id, const string& title, int priority, string& message) {
        if (tasksById.count(id)) {
            message = "Ошибка: задача с таким id уже существует.";
            return false;
        }
        if (title.empty()) {
            message = "Ошибка: название задачи не может быть пустым.";
            return false;
        }
        Task t{id, title, priority, "pending"};
        tasksById[id] = t;
        heap.push({priority, counter++, id});
        message = "Задача добавлена.";
        return true;
    }

    const Task* findById(int id) const {
        auto it = tasksById.find(id);
        if (it == tasksById.end()) return nullptr;
        return &it->second;
    }

    bool popNext(Task& outTask) {
        while (!heap.empty()) {
            HeapItem item = heap.top();
            heap.pop();
            auto it = tasksById.find(item.id);
            if (it != tasksById.end() && it->second.status == "pending") {
                it->second.status = "done";
                history.push_back(it->second);
                outTask = it->second;
                return true;
            }
        }
        return false;
    }

    const vector<Task>& getHistory() const {
        return history;
    }
};

int main() {
    TaskManager manager;
    int choice = -1;

    while (choice != 0) {
        cout << "\n=== Диспетчер задач ===\n"
             << "1. Добавить задачу | 2. Найти по id | 3. Выполнить приоритетную | 4. История | 0. Выход\nВыбор: ";
        if (!(cin >> choice)) {
            if (cin.eof()) break;
            cin.clear();
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
            cout << "Некорректный ввод.\n";
            continue;
        }
        cin.ignore(numeric_limits<streamsize>::max(), '\n');

        if (choice == 1) {
            int id, priority;
            string title;
            cout << "ID: ";
            if (!(cin >> id)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Ошибка: ID должен быть числом.\n";
                continue;
            }
            cin.ignore(numeric_limits<streamsize>::max(), '\n');

            cout << "Название: ";
            getline(cin, title);

            cout << "Приоритет (число): ";
            if (!(cin >> priority)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Ошибка: приоритет должен быть числом.\n";
                continue;
            }
            cin.ignore(numeric_limits<streamsize>::max(), '\n');

            string msg;
            manager.addTask(id, title, priority, msg);
            cout << msg << "\n";

        } else if (choice == 2) {
            int id;
            cout << "ID для поиска: ";
            if (!(cin >> id)) {
                cin.clear();
                cin.ignore(numeric_limits<streamsize>::max(), '\n');
                cout << "Ошибка: ID должен быть числом.\n";
                continue;
            }
            cin.ignore(numeric_limits<streamsize>::max(), '\n');

            const Task* t = manager.findById(id);
            if (!t) {
                cout << "Задача не найдена.\n";
            } else {
                cout << "[" << t->id << "] " << t->title
                     << " | приоритет: " << t->priority
                     << " | статус: " << t->status << "\n";
            }

        } else if (choice == 3) {
            Task t;
            if (!manager.popNext(t)) {
                cout << "Очередь задач пуста.\n";
            } else {
                cout << "Выполнена задача [" << t.id << "] " << t.title
                     << " (приоритет " << t.priority << ")\n";
            }

        } else if (choice == 4) {
            const auto& hist = manager.getHistory();
            if (hist.empty()) {
                cout << "История пуста.\n";
            } else {
                for (const auto& t : hist) {
                    cout << "[" << t.id << "] " << t.title
                         << " | приоритет: " << t.priority
                         << " | статус: " << t.status << "\n";
                }
            }
        } else if (choice != 0) {
            cout << "Неизвестная команда.\n";
        }
    }
    return 0;
}
