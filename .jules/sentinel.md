## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-24 - Prevent URI-based XSS in User-Controlled Links

**Vulnerability:** URI-based Cross-Site Scripting (XSS) via dangerous protocols like `javascript:`, `data:`, and `vbscript:` in attachment and summary links.

**Learning:** Standard HTML entity escaping (via `esc`) only prevents attribute breakout; it does not stop the browser from executing code if the URL itself uses a malicious protocol.

**Prevention:** All user-provided URLs rendered in `href` attributes must be sanitized through a protocol whitelist/blacklist (e.g., `safeHref`) and subsequently escaped for the HTML context using `esc(safeHref(url))`.
