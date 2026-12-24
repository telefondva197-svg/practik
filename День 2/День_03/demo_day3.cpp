#include "manager.hpp"
#include <iostream>

using namespace taskflow;

int main() {
    TaskManager tm;

    std::cout << "-- Невалидные данные --\n";
    for (auto [title, pr] : std::vector<std::pair<std::string,int>>{
             {"ab", 2}, {"Нормальная задача", 9}, {"   ", 1}}) {
        auto r = tm.add_task(title, pr);
        std::cout << title << " -> " << (r.ok ? "OK" : r.message) << "\n";
    }
    std::cout << "В коллекции: " << tm.get_all_tasks().size() << "\n";

    std::cout << "\n-- Валидные --\n";
    tm.add_task("Купить молоко", 2, {"home"});
    tm.add_task("Сдать отчёт", 1, {"work"});
    tm.add_task("Позвонить маме", 4);

    std::cout << "\n-- CRUD --\n";
    std::cout << "complete 1: " << tm.complete_task(1).message << "\n";
    std::cout << "complete 99: " << tm.complete_task(99).message << "\n";
    std::cout << "delete 2: " << tm.delete_task(2).message << "\n";

    std::cout << "\n-- ДЗ: поиск 'МОЛО' --\n";
    for (auto& t : tm.search_by_title("МОЛО")) std::cout << t.title << "\n";

    auto s = tm.stats();
    std::cout << "\n-- ДЗ: статистика --\n"
              << "total=" << s.total << " done=" << s.done
              << " remaining=" << s.remaining << "\n";
}