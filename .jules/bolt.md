## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-07-04 - Calendar Rendering Complexity
**Learning:** Filtering thousands of homework and event items inside a 42-iteration calendar loop is O(42 * (N+E)), which causes noticeable stutter during navigation as the dataset grows.
**Action:** Pre-calculate date-indexed hash maps (O(N+E)) and generate date strings once at the start of the render pass to achieve O(N + E + 42) complexity.
