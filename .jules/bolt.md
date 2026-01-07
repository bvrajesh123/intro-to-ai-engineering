## 2024-05-23 - Sequential API Calls
**Learning:** The application was fetching stock data sequentially for each ticker, leading to linear latency growth (e.g., 3 tickers = 3x latency).
**Action:** Implemented `ThreadPoolExecutor` to parallelize these I/O bound requests. Future implementations involving multiple external API calls should default to parallel execution where order dependencies don't prohibit it.
