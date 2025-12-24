## 2024-05-23 - [Parallel API Calls]
**Learning:** Sequential API calls in a loop (N > 1) are a major performance bottleneck for user-facing endpoints. Python's `ThreadPoolExecutor` is a low-effort, high-impact fix for I/O bound tasks.
**Action:** When seeing loops over network requests, always check if they can be parallelized. Ensure results are collected in order if the downstream logic depends on it.
