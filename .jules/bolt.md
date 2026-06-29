## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2025-05-14 - Calendar Grid Render Bottleneck
**Learning:** Performing $O(N+E)$ filtering of large datasets inside a fixed-size loop (like 42 days of a calendar) is an $O(k \times (N+E))$ bottleneck that degrades linearly with data size.
**Action:** Pre-calculate date-indexed maps ($O(N)$) and pre-filter relevant sub-ranges ($O(E)$) before entering the rendering loop to achieve $O(N+E+k)$ performance.
