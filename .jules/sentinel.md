## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Prevent XSS via Inline Event Handler Attribute Breakout

**Vulnerability:** Malicious item IDs containing single quotes and parentheses could break out of inline event handlers like `onclick="toggleDone('${esc(id)}')"`. Even if `esc()` escapes quotes to `&#39;`, the browser decodes these entities before executing the JavaScript, allowing XSS.

**Learning:** String interpolation in inline event handlers is dangerous when dealing with user-controlled IDs. Browser decoding of HTML entities in attributes happens before JavaScript execution.

**Prevention:** Avoid interpolating variables into inline event handler strings. Instead, pass `this` to the handler and retrieve the ID from a `data-id` attribute on the element or its parent using `el.closest('[data-id]').dataset.id`.
