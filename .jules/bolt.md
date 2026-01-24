## 2024-05-23 - Sequential API Fetching
**Learning:** The backend `api_report` endpoint was fetching stock data sequentially. With 3 tickers, this tripled the latency.
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize I/O bound external API calls.
