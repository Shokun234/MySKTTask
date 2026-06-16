## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-16 - Prevent Attribute-Breakout XSS in Event Handlers
**Vulnerability:** XSS via attribute breakout in dynamically generated HTML event handlers (e.g., `onclick`).
**Learning:** Browser decodes HTML entities (like `&#39;`) in inline event handlers before execution. Escaping alone is insufficient if IDs or strings are interpolated directly into handler strings.
**Prevention:** Stop interpolating user-controlled strings into inline event handlers. Pass `this` to handlers and use `el.closest('[data-id]').dataset.id` or hidden inputs to retrieve state securely.
