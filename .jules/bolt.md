## 2025-02-18 - [Sync I/O Parallelization]
**Learning:** In synchronous Flask routes, `concurrent.futures.ThreadPoolExecutor` effectively parallelizes external API calls (like Polygon.io) without requiring a full async rewrite. This provided a 3x speedup for 3 tickers.
**Action:** Identify loops performing independent blocking network requests and refactor them to use `executor.map` to preserve order while executing concurrently.
