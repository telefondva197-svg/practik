#include <iostream>
#include <limits>
#include <string>
#include "Inventory.h"
#include "SearchModule.h"
#include "AuditModule.h"
#include "FileModule.h"

void printDevices(const std::vector<Device>& list) {
    if (list.empty()) {
        std::cout << "Список пуст.\n";
        return;
    }
    for (const auto& d : list) {
        std::cout << "[" << d.id << "] " << d.name << " | " << d.department
                  << " | Лет: " << d.yearsInUse << " | Исправен: " << (d.isWorking ? "Да" : "Нет") << "\n";
    }
}

int main() {
    Inventory inv;
    inv.addDevice("Ноутбук Lenovo", "Бухгалтерия", 4, true);
    inv.addDevice("Принтер HP", "Отдел кадров", 7, false);

    int choice = -1;
    while (choice != 0) {
        std::cout << "\n=== InventoCPP ===\n"
                  << "1. Показать все | 2. Поиск | 3. Аудит износа | 4. Сохранить/Загрузить файл | 0. Выход\nВыбор: ";
        if (!(std::cin >> choice)) {
            break;
        }
        std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

        if (choice == 1) {
            printDevices(inv.getAll());
        } else if (choice == 2) {
            int sub = 0;
            std::cout << "1. По отделу | 2. Неисправные\nВыбор: ";
            if (!(std::cin >> sub)) {
                break;
            }
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

            if (sub == 1) {
                std::string dept;
                std::cout << "Введите отдел: ";
                std::getline(std::cin, dept);
                printDevices(SearchModule::findByDepartment(inv.getAll(), dept));
            } else if (sub == 2) {
                printDevices(SearchModule::getBrokenDevices(inv.getAll()));
            }
        } else if (choice == 3) {
            const auto& all = inv.getAll();
            int writeOff = AuditModule::countForWriteOff(all);
            std::cout << "Устройств на списание: " << writeOff << "\n";
            for (const auto& d : all) {
                if (AuditModule::needsReplacement(d)) {
                    std::cout << "  [" << d.id << "] " << d.name << " (" << d.department << ")\n";
                }
            }
        } else if (choice == 4) {
            int sub = 0;
            std::cout << "1. Сохранить в файл | 2. Загрузить из файла\nВыбор: ";
            if (!(std::cin >> sub)) {
                break;
            }
            std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

            std::string filename;
            std::cout << "Имя файла: ";
            std::getline(std::cin, filename);

            if (sub == 1) {
                if (FileModule::saveToFile(inv.getAll(), filename)) {
                    std::cout << "Сохранено в " << filename << "\n";
                } else {
                    std::cout << "Ошибка открытия файла.\n";
                }
            } else if (sub == 2) {
                auto loaded = FileModule::loadFromFile(filename);
                std::cout << "Загружено устройств: " << loaded.size() << "\n";
                printDevices(loaded);
            }
        }
    }
    return 0;
}
