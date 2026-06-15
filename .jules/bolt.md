## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2025-05-15 - Redundant Dashboard Passes
**Learning:** Calculating statistics (pending, overdue, done) and per-subject progress using separate `filter` calls and nested loops is highly inefficient. It results in an $O(S \times N)$ complexity (Subjects × Homeworks) and redundant execution of `todayStr()`.
**Action:** Use a single $O(N)$ pass over the data with a hash map to aggregate all statistics and progress data simultaneously. Hoist `todayStr()` outside of the loop to minimize overhead.
