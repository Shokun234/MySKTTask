## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-15 - Double Protection for User-Controlled Links

**Vulnerability:**
XSS via dangerous protocols (e.g., `javascript:`) and attribute-breakout (e.g., `"><script>`).

**Learning:**
Escaping HTML special characters is sufficient to prevent attribute breakout but does not stop protocol-based XSS. Conversely, checking protocols without escaping remains vulnerable to attribute injection.

**Prevention:**
Always use a two-layered defense for user-provided URLs: 1) a protocol whitelist/blacklist (e.g., `safeHref`) followed by 2) standard HTML entity escaping (e.g., `esc()`). Pattern: `href="${esc(safeHref(url))}"`.
