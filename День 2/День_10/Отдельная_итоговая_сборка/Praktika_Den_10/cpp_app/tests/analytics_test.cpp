#include "analytics.hpp"
#include <cassert>

int main() {
    using namespace taskflow;
    AnalyticsService service;
    const auto empty = service.build_summary({});
    assert(empty.total == 0);
    assert(empty.done == 0);
    assert(empty.completion_rate == 0.0);

    std::vector<Task> tasks{
        {1, "A", 1, true, {"work", "urgent"}},
        {2, "B", 2, false, {"work", "home"}},
        {3, "C", 1, true, {"work"}}
    };
    const auto report = service.build_summary(tasks);
    assert(report.total == 3);
    assert(report.done == 2);
    assert(report.by_priority.size() == 2);
    assert(report.top_tags.front().first == "work");
    assert(report.top_tags.front().second == 3);
}
