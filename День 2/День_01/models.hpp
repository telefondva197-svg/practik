#pragma once
#include <string>
#include <vector>
#include <optional>

namespace taskflow {

enum class Priority : int {
    LOW = 1,
    MEDIUM = 2,
    HIGH = 3,
    CRITICAL = 4
};

struct Task {
    int id = 0;
    std::string title;
    Priority priority = Priority::MEDIUM;
    bool is_done = false;
    std::vector<std::string> tags;
};

struct TaskUpdate {
    std::optional<std::string> title;
    std::optional<Priority> priority;
    std::optional<bool> is_done;
    std::optional<std::vector<std::string>> tags;
};

} // namespace taskflow