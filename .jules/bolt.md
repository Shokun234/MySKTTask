## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-06-24 - Calendar Grid Pre-aggregation
**Learning:** Nested filtering inside a 42-day calendar loop is a significant bottleneck. Pre-aggregating data into hash maps is effective, but multi-day events require careful handling. Treating events with missing end dates as indefinite means they must be counted for every grid day after their start date.
**Action:** Use a single pass to populate date-indexed hash maps for both homeworks and events before entering the grid loop. For events, iterate through the grid dates they overlap to ensure all dots are rendered.
