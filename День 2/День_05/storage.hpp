#pragma once
#include <filesystem>
#include <optional>
#include <string>
#include <vector>

namespace taskflow {

struct Task {
    int id = 0;
    std::string title;
    int priority = 0;
    bool done = false;
};

// Контракт хранилища (День 2)
class IStorage {
public:
    virtual ~IStorage() = default;
    virtual void save_all(const std::vector<Task>& tasks) = 0;
    virtual std::vector<Task> load_all() = 0;
};

class CsvStorage : public IStorage {
public:
    explicit CsvStorage(std::filesystem::path filepath = "data/tasks.csv");

    void save_all(const std::vector<Task>& tasks) override;
    std::vector<Task> load_all() override;

    // домашнее задание
    std::vector<Task> restore_from_backup();

private:
    static std::string escape_field(const std::string& field);
    static std::string unescape_field(const std::string& field);

    std::filesystem::path path_;
    std::filesystem::path backup_path_;
};

} // namespace taskflow