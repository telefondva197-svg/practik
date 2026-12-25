#pragma once
#include <string>
#include <unordered_map>
#include <vector>
struct Task { int id{}; std::string title; int priority{}; bool completed{false}; };
class TaskManager {
public:
    int add(const std::string& title, int priority);
    std::vector<Task> list() const;
    bool complete(int id);
    bool remove(int id);
private:
    int next_id_{1};
    std::unordered_map<int, Task> tasks_;
};
