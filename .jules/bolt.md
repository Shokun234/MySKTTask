## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2026-06-26 - Timezone-Safe Date Aggregation
**Learning:** Using `new Date(s + 'T00:00:00')` followed by `toISOString().slice(0, 10)` in a loop to generate date keys can cause one-day shifts if the local timezone has a positive offset, even when forced to midnight. This is because `toISOString` always uses UTC.
**Action:** When aggregating data for a range of dates already identified as ISO strings (YYYY-MM-DD), iterate through a pre-calculated array of those strings or use string-based comparisons/increments to avoid repeated and error-prone `Date` object conversions.
