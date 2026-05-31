## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-05-31 - Double Sanitization for URL Attributes
**Vulnerability:** Attribute-breakout XSS in sanitized URLs.
**Learning:** Protocol sanitization (e.g., blocking `javascript:`) is insufficient if the resulting string is injected directly into an HTML attribute without escaping. An attacker can use characters like `"` to close the attribute and inject new ones (e.g., `onmouseover`).
**Prevention:** Always wrap sanitized URLs in an HTML-escaping function (like `esc()`) before rendering them in templates.
