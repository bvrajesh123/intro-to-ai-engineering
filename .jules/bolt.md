## 2024-03-24 - Parallelizing API Requests
**Learning:** Python's `ThreadPoolExecutor` is highly effective for I/O-bound tasks like multiple API calls, providing linear speedups proportional to the number of requests (up to the worker limit).
**Action:** Always check for sequential API calls in loops and parallelize them if order independence (or order preservation via `map`) applies.
