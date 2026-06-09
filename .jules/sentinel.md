## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2023-10-27 - Prevent XSS via Attribute Breakout and Dangerous Protocols

**Vulnerability:**
Interpolating user-controlled data (like IDs or URLs) directly into HTML attributes (e.g., `onclick`, `href`) can lead to XSS even with standard HTML escaping. Browser's decode HTML entities in attributes before execution, allowing single quote breakouts in event handlers or `javascript:` execution in links.

**Learning:**
Escaping is context-dependent. HTML escaping (`esc()`) is sufficient for `textContent`, but for event handlers, data should be stored in `data-*` attributes and accessed via DOM methods. URLs must be validated against a whitelist of safe protocols.

**Prevention:**
1. Avoid string interpolation in event handlers; use `el.closest('[data-id]').dataset.id`.
2. Implement a `safeHref` utility to block `javascript:`, `data:`, and `vbscript:` protocols.
3. Use hidden inputs within modals to store temporary state instead of passing it through dynamic HTML strings.
