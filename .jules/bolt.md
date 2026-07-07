## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-07-07 - Calendar Rendering Complexity
**Learning:** The calendar view previously iterated 42 times, performing a full filter on both the homework and event arrays in each iteration. This resulted in O(42 * (N + E)) complexity, which caused noticeable lag (approx 18ms-64ms) as data volume increased.
**Action:** Pre-calculate date-indexed maps (O(N) for homeworks and O(E*42) for events) once before the rendering loop. This reduces the loop complexity to O(42) constant lookups, resulting in an approx 50-60% speedup.
