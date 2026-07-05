## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-07-05 - Combined Attribute and Protocol Sanitization
**Vulnerability:** XSS via `javascript:` URIs in homework attachments and summary links, combined with potential attribute injection if not properly escaped.
**Learning:** Using `esc()` alone protects against HTML/attribute injection but allows dangerous protocols like `javascript:`. Using `safeHref()` alone prevents dangerous protocols but might leave the application vulnerable to attribute injection if the URL contains quotes.
**Prevention:** Always combine protocol filtering with output escaping for user-provided URLs in HTML attributes: `href="${esc(safeHref(url))}"`.
