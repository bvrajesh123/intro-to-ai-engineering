## 2025-02-19 - Missing Parallelization
**Learning:** The memory context indicated `ThreadPoolExecutor` was used for parallel requests, but inspection of `server.py` revealed sequential execution. This discrepancy suggests that documentation or memory can drift from the actual codebase state.
**Action:** Always verify "known" performance features in the source code before assuming they exist. When finding such regressions (or missing features), implementing them is often a low-hanging fruit for performance wins.
