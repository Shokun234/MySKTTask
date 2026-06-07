## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2025-05-15 - Consolidating Statistics and Subject Progress
**Learning:** Calculating dashboard statistics and subject-specific progress using multiple `.filter()` calls results in $O(kN)$ complexity and redundant array traversals. Consolidating these into a single $O(N)$ pass using an object-based accumulator significantly reduces CPU cycles and memory allocations.
**Action:** Always look for opportunities to merge multiple derived data calculations into a single loop pass when dealing with the same source array.
