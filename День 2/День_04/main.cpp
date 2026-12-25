#include "exceptions.hpp"
#include "logger.hpp"

#include <iostream>
#include <map>
#include <string>

namespace taskflow {

class Validator {
public:
    static void validate_task(const std::string& title, int priority) {
        if (title.find_first_not_of(" \t\n") == std::string::npos)
            throw ValidationError("Название задачи не может быть пустым.");
        if (priority < 1 || priority > 5)
            throw ValidationError("Приоритет должен быть в диапазоне 1..5.");
    }
};

class TaskManager {
public:
    explicit TaskManager(Logger& logger) : logger_(logger) {}

    void create_task(const std::string& title, int priority) {
        Validator::validate_task(title, priority);
        int id = next_id_++;
        titles_[id] = title;
        logger_.info("TaskManager", "Создана задача #" + std::to_string(id));
    }

    void delete_task(int id) {
        if (!titles_.count(id)) {
            logger_.warning("TaskManager",
                "Попытка обращения к несуществующему ID: " + std::to_string(id));
            throw TaskNotFoundError("Задача #" + std::to_string(id) + " не найдена.");
        }
        titles_.erase(id);
        logger_.info("TaskManager", "Удалена задача #" + std::to_string(id));
    }

private:
    Logger& logger_;
    int next_id_ = 1;
    std::map<int, std::string> titles_;
};

} // namespace taskflow

int main() {
    using namespace taskflow;
    Logger logger;
    TaskManager mgr(logger);

    auto run = [&](const char* label, auto fn) {
        try {
            fn();
            std::cout << "OK: " << label << "\n";
        } catch (const TaskFlowError& e) {
            logger.error("CLI", std::string(label) + ": " + e.what());
            std::cout << "Перехвачено: " << e.what() << "\n";
        }
    };

    run("создание задачи",      [&]{ mgr.create_task("Подготовить отчёт", 3); });
    run("пустое имя",           [&]{ mgr.create_task("   ", 3); });
    run("отрицательный приоритет", [&]{ mgr.create_task("Задача", -1); });
    run("несуществующий ID",    [&]{ mgr.delete_task(999); });
    return 0;
}