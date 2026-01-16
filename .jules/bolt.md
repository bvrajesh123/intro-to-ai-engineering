## 2024-05-22 - [Backend] Parallel API Fetching
**Learning:** Python's `concurrent.futures.ThreadPoolExecutor` provides a simple, standard-library solution for parallelizing I/O-bound tasks in Flask without adding complex dependencies like Celery or asyncio (which would require rewriting the sync codebase).
**Action:** Use `ThreadPoolExecutor` for any sequential API calls in synchronous backend routes. Always verify with a mocked latency benchmark.
