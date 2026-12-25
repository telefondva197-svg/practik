#pragma once
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
struct Task { int id{}; std::string title; int priority{}; bool completed{false}; std::vector<std::string> tags; };
class TaskManager {
public:
 bool add_task(Task task);
 const Task* get_task(int id) const;
 bool update_status(int id,bool completed);
 bool remove_task(int id);
 std::vector<int> find_by_tag(const std::string& tag) const;
 std::size_t size() const noexcept;
private:
 std::unordered_map<int,Task> tasks_;
 std::unordered_map<std::string,std::unordered_set<int>> tag_index_;
};
