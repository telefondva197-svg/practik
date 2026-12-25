#pragma once
#include <string>
#include <utility>
#include <vector>
#include "models.hpp"

namespace taskflow {
struct SummaryReport {
    std::size_t total{0};
    std::size_t done{0};
    double completion_rate{0.0};
    std::vector<std::pair<int, std::size_t>> by_priority;
    std::vector<std::pair<std::string, std::size_t>> top_tags;
};

class AnalyticsService {
public:
    SummaryReport build_summary(const std::vector<Task>& tasks) const;
    std::string render_markdown(const SummaryReport& report) const;
    void export_markdown(const SummaryReport& report, const std::string& filename) const;
};
}
