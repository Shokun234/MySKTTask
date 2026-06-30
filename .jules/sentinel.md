## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.
## 2026-06-30 - Mitigate XSS and Broken Access Control
**Vulnerability:** XSS via `javascript:` URLs in `href` attributes and unauthorized state modification via console.
**Learning:** Even with IIFE encapsulation, functions exposed to the global scope for HTML event handlers can be called by users. Similarly, user-provided URLs in `href` attributes are a common XSS vector.
**Prevention:** Always implement `isAdmin()` checks at the start of all state-modifying functions. Use a `safeHref` utility to block dangerous URI protocols like `javascript:`, `data:`, and `vbscript:` before rendering `href` attributes.
