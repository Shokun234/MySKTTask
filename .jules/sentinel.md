## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-23 - Robust ID Retrieval and URL Sanitization
**Vulnerability:** XSS via `javascript:` URLs in homework attachments and potential attribute breakout in event handlers.
**Learning:** Centralizing ID retrieval via a `getId(el)` helper is safer than string interpolation in HTML, but requires strict null-safety because `typeof null` is `"object"` in JavaScript, which can break "Add" actions that pass `null`.
**Prevention:** Use a null-safe `getId` utility that explicitly handles `null`/`undefined` before attempting DOM traversal like `closest()`. Use a whitelist-based `safeHref` utility for all user-provided links.
