## 2026-01-27 - Sequential External API Calls
**Learning:** The application was making sequential HTTP requests to Polygon.io for multiple tickers, causing linear latency growth. Parallelizing these I/O-bound tasks with `ThreadPoolExecutor` yielded a 3x speedup for 3 tickers.
**Action:** Always check for `for` loops iterating over I/O operations (API calls, DB queries) and verify if they can be parallelized.
