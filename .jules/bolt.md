## 2024-02-14 - Concurrent API Calls in Flask
**Learning:** Python's `requests` library is blocking. In a Flask route handling multiple external API calls sequentially, this leads to linear latency growth (sum of all latencies).
**Action:** Use `concurrent.futures.ThreadPoolExecutor` to parallelize IO-bound operations like API calls. This reduces the total time to approximately the longest single request latency (max of latencies) plus overhead.
