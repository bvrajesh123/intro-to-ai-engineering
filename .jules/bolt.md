# Bolt Journal

## 2024-05-22 - Parallelizing Sequential API Calls
**Learning:** Sequential API calls in Flask routes significantly degrade performance as user request size increases (N+1 latency).
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize I/O bound tasks like API requests while preserving result order.
