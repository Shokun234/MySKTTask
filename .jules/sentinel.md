## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2024-05-30 - Secure Event Handlers via Dataset

**Vulnerability:** XSS and attribute breakout via string interpolation of identifiers in inline event handlers (e.g., `onclick="func('${id}')"`).
**Learning:** Even when identifiers are expected to be safe, direct interpolation into HTML attributes is a risk. Using `data-*` attributes and retrieving them via `this.dataset` or `this.closest().dataset` is a much safer pattern as it avoids the need for complex nested escaping.
**Prevention:** Avoid interpolating user-controlled data directly into event handler strings. Use `data-id` and DOM traversal/retrieval in the handler script.
