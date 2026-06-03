## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-03 - Prevent XSS via Attribute Breakout

**Vulnerability:**
Malicious user input in fields like IDs or URLs could break out of HTML attribute quotes (e.g., `onclick="func('${id}')"`) to execute arbitrary JavaScript (XSS).

**Learning:**
Interpolating variables directly into inline event handler strings is dangerous if the variables contain quotes or other special characters. Using the `dataset` API (`data-id`) and retrieving values via `this.dataset.id` or `this.closest('.hw').dataset.id` is a much safer pattern as it avoids manual string escaping for event handlers.

**Prevention:**
Always use `data-*` attributes for passing dynamic data to inline event handlers. Use a whitelist-based `safeUrl` helper for all `href` and `src` attributes to block `javascript:` URIs and other unsafe protocols.
