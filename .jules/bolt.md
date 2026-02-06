## 2025-02-19 - Sequential API Calls Bottleneck
**Learning:** The application was making sequential blocking calls to the Polygon API for each ticker. For N tickers, this multiplied latency by N.
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize I/O-bound operations. Even with a small N (3), the speedup is significant (3x).
