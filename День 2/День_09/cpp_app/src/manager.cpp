#include "task_manager.hpp"
#include <stdexcept>
int TaskManager::add(const std::string& title, int priority) {
    if (title.empty() || priority < 1) throw std::invalid_argument("invalid task");
    const int id = next_id_++;
    tasks_.emplace(id, Task{id, title, priority, false});
    return id;
}
std::vector<Task> TaskManager::list() const {
    std::vector<Task> result;
    result.reserve(tasks_.size());
    for (const auto& item : tasks_) result.push_back(item.second);
    return result;
}
bool TaskManager::complete(int id) {
    auto it = tasks_.find(id);
    if (it == tasks_.end()) return false;
    it->second.completed = true;
    return true;
}
bool TaskManager::remove(int id) { return tasks_.erase(id) != 0; }
