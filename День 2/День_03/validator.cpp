#include "validator.hpp"
#include <algorithm>
#include <cctype>
#include <regex>

namespace taskflow {

ValidationResult validate_task_data(const std::string& title, int priority) {
    // Проверка «не только пробелы» + длина >= 3 (в байтах, как в эталоне)
    if (title.find_first_not_of(" \t\n\r") == std::string::npos || title.size() < 3) {
        return {false, "Название задачи короче 3 символов"};
    }
    if (priority < 1 || priority > 4) {
        return {false, "Приоритет должен быть от 1 до 4"};
    }
    return {true, "OK"};
}

ValidationResult validate_tags(const std::vector<std::string>& tags) {
    static const std::regex pattern("^[A-Za-z0-9_\\-]{1,20}$");
    for (const auto& tag : tags) {
        if (!std::regex_match(tag, pattern)) {
            return {false, "Некорректный тег: " + tag};
        }
    }
    return {true, "OK"};
}

} // namespace taskflow