## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-20 - Prevent Attribute-Breakout XSS in Event Handlers

**Vulnerability:** XSS via item ID injection in inline event handlers.
**Learning:** HTML entities (like `&#39;`) in inline event handlers (e.g., `onclick`) are decoded by the browser before JavaScript execution. This allows an attacker to use a payload like `');alert('XSS');//` even if single quotes are escaped as `&#39;`, as the decoded quote breaks out of the function call in the attribute string.
**Prevention:** Avoid interpolating user-controlled IDs directly into inline event handler strings. Instead, pass `this` and retrieve IDs from the DOM (e.g., via `data-id` attributes and `el.closest('[data-id]').dataset.id`).
