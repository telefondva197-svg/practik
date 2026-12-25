#include "task_manager.hpp"
bool TaskManager::add_task(Task task) {
    const int id = task.id;
    auto result = tasks_.emplace(id, std::move(task));
    if (!result.second) return false;
    for (const auto& tag : result.first->second.tags) {
        tag_index_[tag].insert(id);
    }
    return true;
}
const Task* TaskManager::get_task(int id) const {
    auto it = tasks_.find(id);
    return it == tasks_.end() ? nullptr : &it->second;
}
bool TaskManager::update_status(int id, bool completed) {
    auto it = tasks_.find(id);
    if (it == tasks_.end()) return false;
    it->second.completed = completed;
    return true;
}
bool TaskManager::remove_task(int id) {
    auto it = tasks_.find(id);
    if (it == tasks_.end()) return false;
    for (const auto& tag : it->second.tags) {
        auto tag_it = tag_index_.find(tag);
        if (tag_it != tag_index_.end()) {
            tag_it->second.erase(id);
            if (tag_it->second.empty()) tag_index_.erase(tag_it);
        }
    }
    tasks_.erase(it);
    return true;
}
std::vector<int> TaskManager::find_by_tag(const std::string& tag) const {
    std::vector<int> result;
    auto it = tag_index_.find(tag);
    if (it != tag_index_.end()) result.assign(it->second.begin(), it->second.end());
    return result;
}
std::size_t TaskManager::size() const noexcept { return tasks_.size(); }
