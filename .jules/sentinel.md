## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - XSS Prevention via Protocol Validation and Dataset Pattern

**Vulnerability:** Cross-Site Scripting (XSS) via `javascript:` URIs in attachments and attribute breakout via unvalidated ID interpolation in inline event handlers.

**Learning:** Standard HTML escaping (`esc`) is insufficient for `href` attributes as it doesn't block dangerous protocols like `javascript:`. Similarly, interpolating IDs directly into `onclick` strings (e.g., `onclick="func('${id}')"`) allows an attacker to break out of the string literal if the ID contains single quotes.

**Prevention:**
1. Use a `safeUrl` helper that whitelists protocols (`http:`, `https:`, `mailto:`, `tel:`) for all `href` attributes.
2. Use the `dataset` pattern (e.g., `data-id="${safeId(id)}"`) and retrieve the ID via `this.closest('.hw').dataset.id` in handlers to avoid string interpolation risks.
3. Always sanitize IDs with a `safeId` helper that restricts characters to alphanumeric, dashes, and underscores.
