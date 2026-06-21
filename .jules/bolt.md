## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-06-21 - Pre-aggregation with Open-ended Ranges
**Learning:** When optimizing a date-based grid with pre-aggregation (e.g., from O(42 * N) to O(N + 42)), items with open-ended ranges (like events without an end date) must be handled by iterating through all grid dates that fall after the start date. Naive range checks can break existing "infinite" visibility logic.
**Action:** Explicitly handle open-ended items by looping over the visible grid dates and applying the state-matching logic to each, ensuring pre-aggregated maps accurately reflect all applicable items.
