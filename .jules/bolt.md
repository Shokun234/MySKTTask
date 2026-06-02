## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-06-02 - Consolidated Statistics Pass
**Learning:** Calculating multiple statistics (counts, per-category progress) using separate `.filter()` or `.map()` calls results in O(kN) complexity. Consolidating these into a single `forEach` pass reduces iterations to O(N) and minimizes object allocations.
**Action:** Always look for opportunities to gather all required data points in a single pass when iterating over large state arrays for rendering.

## 2026-06-02 - Rendering-Cycle Cache
**Learning:** Calling utility functions that create new objects (like `new Date()`) or perform string operations inside loops or multiple times during a render pass adds unnecessary overhead.
**Action:** Implement a transient cache (e.g., `renderTodayCache`) that is initialized at the start of a render cycle and cleared at the end to ensure stable, performant access to frequently used values.
