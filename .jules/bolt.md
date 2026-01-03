## 2026-01-03 - [Sequential API Calls Bottleneck]
**Learning:** The backend `api_report` endpoint was executing external API calls (Polygon) sequentially in a loop, causing latency to scale linearly with the number of tickers.
**Action:** Always check for opportunities to parallelize IO-bound operations (external API calls) using `ThreadPoolExecutor`, especially when multiple independent requests are made.
