## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-01 - Prevent XSS via Attribute Breakout and javascript: URIs
**Vulnerability:** Inline event handlers like `onclick="toggleDone('${id}')"` were vulnerable to attribute breakout if the ID contained quotes, and `href` attributes were vulnerable to `javascript:` URIs.
**Learning:** Standard HTML escaping (`esc`) is insufficient for URL safety in `href` and doesn't prevent logic issues in complex inline handlers. Using `data-id` and DOM-based retrieval (`dataset.id`) is a more robust security pattern.
**Prevention:** Use `safeUrl` to whitelist protocols for all dynamic links and prefer `dataset` over string interpolation for passing identifiers to event handlers.
