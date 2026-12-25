#include "task_manager.hpp"
#include <iostream>
int main() {
    TaskManager manager;
    manager.add("Review refactoring", 2);
    for (const auto& task : manager.list()) {
        std::cout << "#" << task.id << " " << task.title << " priority=" << task.priority << "\n";
    }
    return manager.complete(1) ? 0 : 1;
}
