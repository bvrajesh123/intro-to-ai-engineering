## 2024-02-14 - Parallel API Requests
**Learning:** `concurrent.futures.ThreadPoolExecutor` significantly improves performance for multiple sequential API calls. However, ensure not to submit tasks multiple times (e.g. in dict comprehension AND in loop), which causes double execution and incorrect timing.
**Action:** Always verify the number of submitted tasks when using executors.
