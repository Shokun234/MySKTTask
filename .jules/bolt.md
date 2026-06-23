## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-06-23 - Dashboard Performance and Nested Filter Passes
**Learning:** Performing multiple independent `filter` operations on a large dataset and then iterating over unique keys for further filtering (as seen in the original `renderDashboard` and `progressHtml`) creates an $O(S \times N)$ bottleneck.
**Action:** Consolidate multiple data-gathering requirements into a single $O(N)$ pass using a hash map for aggregation. This drastically reduces the number of iterations and redundant checks.
