## 2024-05-23 - Parallelizing API Requests
**Learning:** Python's `ThreadPoolExecutor` is highly effective for parallelizing I/O-bound tasks like external API calls, even with the GIL. In `server.py`, replacing sequential requests with concurrent execution reduced processing time for 3 tickers from ~3s to ~1s.
**Action:** Always check for sequential loop-based API calls in request handlers and consider parallelization using `concurrent.futures`. Ensure to preserve the order of results if the downstream logic depends on it.
