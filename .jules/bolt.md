## 2024-05-22 - Parallelizing API Calls
**Learning:** Sequential network requests in `server.py` significantly slowed down the response time (linear growth with number of tickers).
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize external API calls. This reduced latency from O(N) to roughly O(1) (bounded by max_workers).
