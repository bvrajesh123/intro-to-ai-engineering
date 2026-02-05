## 2024-05-21 - Parallelization of API Calls
**Learning:** The memory stated `ThreadPoolExecutor` was used, but the code was sequential. Trust code over memory. Sequential API calls for multiple tickers caused 3x latency.
**Action:** Always verify "optimized" code actually implements the optimization. Use `executor.map` to maintain order easily.
