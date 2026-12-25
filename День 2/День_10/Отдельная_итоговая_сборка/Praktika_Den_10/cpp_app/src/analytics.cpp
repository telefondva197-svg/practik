#include "analytics.hpp"
#include <algorithm>
#include <fstream>
#include <map>
#include <sstream>

namespace taskflow {
SummaryReport AnalyticsService::build_summary(const std::vector<Task>& tasks) const {
    SummaryReport report;
    report.total = tasks.size();
    std::map<int, std::size_t> priorities;
    std::map<std::string, std::size_t> tags;
    for (const auto& task : tasks) {
        if (task.is_done) ++report.done;
        ++priorities[task.priority];
        for (const auto& tag : task.tags) ++tags[tag];
    }
    report.completion_rate = report.total
        ? static_cast<double>(report.done) * 100.0 / static_cast<double>(report.total)
        : 0.0;
    for (const auto& item : priorities) report.by_priority.push_back(item);
    for (const auto& item : tags) report.top_tags.push_back(item);
    std::sort(report.top_tags.begin(), report.top_tags.end(),
        [](const auto& a, const auto& b) {
            if (a.second != b.second) return a.second > b.second;
            return a.first < b.first;
        });
    if (report.top_tags.size() > 3) report.top_tags.resize(3);
    return report;
}

std::string AnalyticsService::render_markdown(const SummaryReport& report) const {
    std::ostringstream out;
    out << "# TaskFlow — аналитический отчёт\n\n"
        << "- Всего задач: **" << report.total << "**\n"
        << "- Выполнено: **" << report.done << "**\n"
        << "- Процент выполнения: **" << report.completion_rate << "%**\n\n"
        << "## Распределение по приоритетам\n\n| Приоритет | Количество |\n|---:|---:|\n";
    if (report.by_priority.empty()) out << "| — | 0 |\n";
    for (const auto& item : report.by_priority)
        out << "| " << item.first << " | " << item.second << " |\n";
    out << "\n## Топ-3 популярных тега\n\n| Тег | Использований |\n|---|---:|\n";
    if (report.top_tags.empty()) out << "| — | 0 |\n";
    for (const auto& item : report.top_tags)
        out << "| " << item.first << " | " << item.second << " |\n";
    return out.str();
}

void AnalyticsService::export_markdown(const SummaryReport& report, const std::string& filename) const {
    std::ofstream output(filename);
    if (!output) throw std::runtime_error("Не удалось создать файл отчёта: " + filename);
    output << render_markdown(report);
}
}
