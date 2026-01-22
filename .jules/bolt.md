## 2026-01-22 - Sequential API Bottleneck
**Learning:** The `api_report` endpoint was fetching Polygon data sequentially, causing high latency (1.5s+ for 3 tickers).
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize external API calls. Capped `max_workers` at 5 to respect rate limits.
