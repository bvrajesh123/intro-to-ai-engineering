## 2024-05-22 - Parallel API Calls
**Learning:** Sequential API calls in the backend were a major bottleneck. Parallelizing them with ThreadPoolExecutor yielded a 3x speedup for 3 tickers.
**Action:** Always check for sequential external API calls in loops and parallelize them if possible, respecting rate limits.
