## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-07-04 - XSS in Date Fallbacks and URI Schemes
**Vulnerability:** User-controlled strings injected into `dueDate` could trigger XSS via the `thaiDate` fallback return, and `javascript:` URIs in homework attachments could execute arbitrary code.
**Learning:** Even utility functions intended for formatting (like dates) can become XSS vectors if they return unsanitized input as a fallback. Furthermore, escaping attributes with `esc()` is insufficient against URI-based XSS; protocol filtering is required.
**Prevention:** Always combine protocol filtering (`safeHref`) with output escaping (`esc`) for attributes, and ensure all fallback paths in template helpers are sanitized.
