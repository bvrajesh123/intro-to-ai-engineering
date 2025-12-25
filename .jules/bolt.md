## 2024-05-23 - Parallelizing API Requests
**Learning:** Sequential API requests are a major bottleneck in backend endpoints. Using `concurrent.futures.ThreadPoolExecutor` provides a significant speedup (5x for 5 requests) with minimal code complexity.
**Action:** Always check for sequential I/O operations in loops and refactor to use parallel execution where order-preserving is manageable (e.g. using `executor.map`).
