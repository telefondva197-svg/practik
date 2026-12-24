#include "contracts.hpp"

namespace taskflow {

class StorageStub final : public IStorage {
public:
    bool save_all(const std::vector<Task>&) override { return true; }
    std::vector<Task> load_all() override { return {}; }
    std::optional<Task> find_by_id(int) override { return std::nullopt; }
};

class TaskManagerStub final : public ITaskManager {
public:
    Task create_task(const std::string& title, Priority priority,
                     const std::vector<std::string>& tags) override {
        return Task{0, title, priority, false, tags};
    }
    std::optional<Task> get_task(int) override { return std::nullopt; }
    std::vector<Task> list_tasks() override { return {}; }
    std::vector<Task> filter_by_tag(const std::string&) override { return {}; }
    std::optional<Task> update_task(int, const TaskUpdate&) override { return std::nullopt; }
    bool delete_task(int) override { return false; }
};

} // namespace taskflow