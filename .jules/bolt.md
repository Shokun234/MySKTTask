## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-07-05 - O(42 * (N+E)) Calendar Rendering Bottleneck
**Learning:** Filtering large homework and event arrays inside a 42-day calendar loop leads to exponential slowdown ((42 \times (N+E))$). Pre-calculating data lookups into maps and pre-generating the calendar's date structure reduces this to (N + E + 42)$.
**Action:** Always pre-calculate data lookups (O(1) maps) before entering repetitive UI rendering loops like calendars or long lists.
