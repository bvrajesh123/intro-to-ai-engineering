## 2026-01-30 - Parallelizing API Calls
**Learning:** Sequential API calls to Polygon.io were a major bottleneck. Parallelizing them with `ThreadPoolExecutor` reduced latency linearly with the number of tickers (e.g., 1.5s -> 0.5s for 3 tickers).
**Action:** Always verify if independent I/O operations can be parallelized using `concurrent.futures`.
