## 2024-05-23 - [Stale Memory vs Reality]
**Learning:** Found that memory described `server.py` as already using `ThreadPoolExecutor`, but the code was sequential. Always trust the code over memory for current state.
**Action:** Verify implementation details in code even if memory suggests a pattern is already present. Re-implemented parallelization using `ThreadPoolExecutor` for a 3x speedup on I/O bound tasks.
