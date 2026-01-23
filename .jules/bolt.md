## 2025-12-21 - Parallel API Requests
**Learning:** Sequential API calls in Flask handlers significantly degrade performance for multi-ticker requests. `ThreadPoolExecutor` is effective for IO-bound tasks but requires careful handling of order (using `map`).
**Action:** Always check for sequential loops over external resources and parallelize them early.
