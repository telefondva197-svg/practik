# TaskFlow — Практика, День 10
## Итоговый релиз, расширение функционала и защита

Самостоятельная реализация задания Дня 10. Этот каталог **не объединён** с материалами других дней.

### Что реализовано
- Аналитический модуль для Python и C++17.
- Расчёт общего количества задач, выполненных задач и процента выполнения.
- Распределение задач по приоритетам.
- Топ-3 популярных тега.
- Команда `report [filename.md]`: вывод отчёта в консоль и необязательный экспорт в Markdown.
- Тесты, включая пустой список (деления на ноль нет).
- CHANGELOG, инструкция по релизу и чек-лист защиты.

### Python
Из корня проекта:
```bash
cd python_app
python -m unittest discover -s tests -v
python main.py
```
Команды в интерактивном режиме:
```text
add Купить молоко | 2 | покупки,дом
add Подготовить отчёт | 1 | работа,учёба
done 1
report
report report.md
exit
```

### C++17
Из корня проекта:
```bash
cd cpp_app
cmake -S . -B build
cmake --build build
./build/taskflow
```
Windows (Visual Studio generator):
```powershell
.\build\Debug\taskflow.exe
```
Пример:
```text
add 2 Купить молоко
add 1 Подготовить отчёт
done 1
report
report report.md
exit
```

### Релиз v1.0.0
После проверки проекта в Git:
```bash
git add .
git commit -m "release(v1.0.0): add analytics and Markdown reports"
git tag -a v1.0.0 -m "Release TaskFlow 1.0.0"
git push origin main
git push origin v1.0.0
```
Тег и отправка на GitHub выполняются в вашем репозитории; локальный архив не может отправить изменения без доступа к вашему GitHub.

### Архитектура и OCP
`AnalyticsService` получает коллекцию задач и не управляет хранением или изменением задач. CLI вызывает аналитический сервис через отдельный модуль. В существующее ядро менеджера аналитика не встроена.
