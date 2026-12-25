# Практика — День 9: рефакторинг и качество

Python 3.10+: `cd python_app && python -m pip install -e .[dev] && taskflow` (или `python -m taskflow`). Проверки: `ruff check .`, `mypy --strict src`, `pytest`.

C++17: `cd cpp_app && cmake -S . -B build && cmake --build build && ctest --test-dir build --output-on-failure`.

Реализованы command dispatch table вместо длинной ветки if/elif, разбиение CLI и доменной логики, аннотации/docstrings, конфигурации pyproject.toml и CMakeLists.txt, статические проверки и регрессионные тесты. CI workflow запускает Python checks и CMake/CTest при push и pull request.
