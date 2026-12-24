#include "validator.hpp"
#pragma once
#include <map>
#include <string>
#include <vector>

namespace taskflow {

struct Task {
    int id;
    std::string title;
    int priority;
    bool done = false;
    std::vector<std::string> tags;
};

struct Stats {
    int total;
    int done;
    int remaining;
};

class TaskManager {
public:
    ValidationResult add_task(const std::string& title, int priority,
                              const std::vector<std::string>& tags = {});
    ValidationResult complete_task(int task_id);
    ValidationResult delete_task(int task_id);

    std::vector<Task> get_all_tasks() const;
    std::vector<Task> get_by_priority(int priority) const;

    // Домашнее задание
    std::vector<Task> search_by_title(const std::string& substring) const;
    Stats stats() const;

private:
    std::map<int, Task> tasks_;
    int next_id_ = 1;
};

} // namespace taskflow