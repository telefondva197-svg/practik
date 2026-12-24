#include "manager.hpp"
#include "validator.hpp"
#include <algorithm>   // <-- std::transform
#include <cctype>      // <-- std::tolower

namespace taskflow {

static std::string to_lower(std::string s) {
    std::transform(s.begin(), s.end(), s.begin(),
                   [](unsigned char c){ return static_cast<char>(std::tolower(c)); });
    return s;
}

ValidationResult TaskManager::add_task(const std::string& title, int priority,
                                       const std::vector<std::string>& tags) {
    auto v = validate_task_data(title, priority);
    if (!v.ok) return v;
    auto vt = validate_tags(tags);
    if (!vt.ok) return vt;

    Task t;
    t.id = next_id_++;
    t.title = title;
    t.priority = priority;
    t.tags = tags;
    tasks_[t.id] = std::move(t);
    return {true, "OK"};
}

ValidationResult TaskManager::complete_task(int task_id) {
    auto it = tasks_.find(task_id);
    if (it == tasks_.end())
        return {false, "Задача с ID " + std::to_string(task_id) + " не найдена"};
    it->second.done = true;
    return {true, "OK"};
}

ValidationResult TaskManager::delete_task(int task_id) {
    if (!tasks_.erase(task_id))
        return {false, "Задача с ID " + std::to_string(task_id) + " не найдена"};
    return {true, "OK"};
}

std::vector<Task> TaskManager::get_all_tasks() const {
    std::vector<Task> out;
    for (const auto& [id, t] : tasks_) out.push_back(t);
    return out;
}

std::vector<Task> TaskManager::get_by_priority(int priority) const {
    std::vector<Task> out;
    for (const auto& [id, t] : tasks_)
        if (t.priority == priority) out.push_back(t);
    return out;
}

std::vector<Task> TaskManager::search_by_title(const std::string& substring) const {
    std::string needle = to_lower(substring);
    std::vector<Task> out;
    for (const auto& [id, t] : tasks_) {
        if (to_lower(t.title).find(needle) != std::string::npos)
            out.push_back(t);
    }
    return out;
}

Stats TaskManager::stats() const {
    Stats s{static_cast<int>(tasks_.size()), 0, 0};
    for (const auto& [id, t] : tasks_) if (t.done) s.done++;
    s.remaining = s.total - s.done;
    return s;
}

} // namespace taskflow