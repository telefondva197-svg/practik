#include "analytics.hpp"
#include <iostream>
#include <sstream>
#include <stdexcept>

int main() {
    using namespace taskflow;
    std::vector<Task> tasks;
    AnalyticsService analytics;
    int next_id = 1;
    std::cout << "TaskFlow Day 10. Команды: add <priority> <title>, done <id>, report [filename.md], list, exit\n";
    std::string line;
    while (std::cout << "> " && std::getline(std::cin, line)) {
        std::istringstream input(line);
        std::string command;
        input >> command;
        try {
            if (command == "exit") break;
            if (command == "add") {
                int priority = 2;
                input >> priority;
                std::string title;
                std::getline(input >> std::ws, title);
                if (title.size() < 3 || priority < 1 || priority > 4)
                    throw std::runtime_error("Название должно быть от 3 символов, приоритет — от 1 до 4");
                tasks.push_back(Task{next_id++, title, priority, false, {}});
                std::cout << "[OK] Создана задача\n";
            } else if (command == "done") {
                int id = 0;
                if (!(input >> id)) throw std::runtime_error("Укажите ID задачи");
                bool found = false;
                for (auto& task : tasks) if (task.id == id) { task.is_done = true; found = true; }
                if (!found) throw std::runtime_error("Задача не найдена");
                std::cout << "[OK] Задача выполнена\n";
            } else if (command == "list") {
                for (const auto& task : tasks)
                    std::cout << "[" << (task.is_done ? "x" : " ") << "] #" << task.id
                              << " (P" << task.priority << ") " << task.title << "\n";
            } else if (command == "report") {
                std::string filename;
                input >> filename;
                const auto report = analytics.build_summary(tasks);
                std::cout << analytics.render_markdown(report);
                if (!filename.empty()) {
                    analytics.export_markdown(report, filename);
                    std::cout << "[OK] Отчёт сохранён: " << filename << "\n";
                }
            } else if (!command.empty()) {
                std::cout << "Неизвестная команда\n";
            }
        } catch (const std::exception& error) {
            std::cout << "[Ошибка] " << error.what() << "\n";
        }
    }
    return 0;
}
