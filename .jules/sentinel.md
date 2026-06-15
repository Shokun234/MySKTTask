## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Prevent Attribute-breakout XSS in Event Handlers
**Vulnerability:** Even when using HTML escaping (like replacing ' with &#39;), inline event handlers (onclick, onchange) are vulnerable because the browser decodes these entities before JavaScript execution. A malicious ID like "xss&#39;);alert(1);(&#39;" can still break out of the string literal.
**Learning:** Avoid interpolating user-controlled data directly into event handler strings in HTML.
**Prevention:** Pass "this" to event handlers and retrieve IDs from data attributes (e.g., el.closest('[data-id]').dataset.id) or use hidden inputs within modals.
