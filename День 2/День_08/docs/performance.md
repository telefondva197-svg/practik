# Performance report — Day 8

Benchmark workload: 20,000 tasks and 10,000 ID lookups/status updates. Python uses `time.perf_counter` and `tracemalloc`; C++ uses `std::chrono`. Run `python_app/benchmark.py` and `cpp_app/build/benchmark` to capture machine-specific measurements.

| Area | Before | After |
|---|---|---|
| ID lookup | Linear scan O(N) | Hash map average O(1) |
| Tag filter | Full scan O(N) | Reverse index by tag |
| Persistence | Save after every mutation | Dirty flag + one batch flush |

Do not treat timings as universal: CPU, OS, compiler and storage affect measurements. Actual benchmark output is printed by the scripts.
\n## Контрольный запуск Python в среде подготовки\n\n```text\nTasks=20000; lookups+updates=10000; time=0.2263s; current=10898.3KB; peak=11291.5KB; tag_index=20000
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
```\n