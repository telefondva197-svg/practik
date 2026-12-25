# День 8 — оптимизация TaskManager
Python 3.10+: `cd python_app && python benchmark.py && python -m unittest discover -s tests -v`
C++17: `cd cpp_app && cmake -S . -B build -DENABLE_SANITIZERS=ON && cmake --build build && ./build/benchmark`
Реализованы hash map по ID (средний O(1)), пакетное сохранение через dirty flag/flush, индекс тегов tag -> set(ID), Python benchmark/tracemalloc и C++ chrono/ASan/UBSan.
