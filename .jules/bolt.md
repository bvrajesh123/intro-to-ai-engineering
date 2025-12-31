## 2024-05-23 - Parallel API Requests
**Learning:** Python's `concurrent.futures.ThreadPoolExecutor` is a highly effective way to optimize I/O-bound operations like external API calls without rewriting the entire application to be async.
**Action:** When handling multiple independent external API requests in Flask (or any synchronous framework), always consider parallelizing them with a thread pool to reduce total latency to `max(request_time)` rather than `sum(request_time)`.
