## 2024-05-23 - Sequential API Fetching Bottleneck
**Learning:** Even with a small number of items (3 tickers), sequential HTTP requests can significantly impact response time. Replacing a simple loop with `ThreadPoolExecutor` provided a 3x speedup (1.5s -> 0.5s) with minimal code complexity.
**Action:** Always check loop bodies for IO-bound operations (like `requests.get`) and parallelize them using `concurrent.futures` when order doesn't strictly matter during the fetch phase (can be re-ordered or collected in order).
