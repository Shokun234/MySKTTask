## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-07-02 - Aligning Optimizations with Data Conventions
**Learning:** When refactoring rendering loops for performance, it's critical to maintain the existing data-handling conventions. In this app, dates are stored and compared as UTC ISO strings (`toISOString().slice(0, 10)`). Using local date math (`new Date() - startD`) for one data type while using string comparisons for another leads to misaligned UI elements (dots) due to timezone offsets.
**Action:** Always verify the "source of truth" comparison logic and ensure optimized paths use identical transformations.
