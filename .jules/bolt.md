## 2024-05-23 - Sequential API Calls in Flask Route
**Learning:** The `api_report` route was fetching stock data for multiple tickers sequentially, causing linear latency growth (approx 0.5s per ticker).
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize IO-bound external API calls in Flask routes, especially when independent requests are made.
