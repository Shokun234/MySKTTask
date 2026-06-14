## 2025-05-14 - Search Filter Bottlenecks
**Learning:** Joining multiple object fields into a single string for search filtering (`[a, b, c].join(' ').includes(q)`) is a major performance anti-pattern. It forces large string allocations and redundant `toLowerCase()` calls on every iteration.
**Action:** Use individual field checks and early-exit logic (`field1.includes(q) || field2.includes(q)`) to minimize memory pressure and CPU cycles.

## 2025-05-14 - Dangers of Naive Date Caching
**Learning:** Caching a "today" date string in a global variable without an automatic invalidation strategy (e.g., at midnight) can lead to stale data if the application stays open for long periods.
**Action:** Only cache such values within a single logical operation (like a render pass) or use a robust invalidation mechanism if global caching is necessary.

## 2025-05-14 - Redundant Parsing in Render Loops
**Learning:** Calling  (or a wrapper like ) inside a render loop (like  called from ) is an unnecessary bottleneck when the data has already been normalized or created as objects/arrays.
**Action:** Ensure data is normalized once upon retrieval (e.g., in ) and accessed directly in render functions to minimize CPU overhead.

## 2025-05-14 - Redundant Parsing in Render Loops
**Learning:** Calling `JSON.parse` (or a wrapper like `parseJson`) inside a render loop (like `summaryCard` called from `map`) is an unnecessary bottleneck when the data has already been normalized or created as objects/arrays.
**Action:** Ensure data is normalized once upon retrieval (e.g., in `normalizeSummary`) and accessed directly in render functions to minimize CPU overhead.
