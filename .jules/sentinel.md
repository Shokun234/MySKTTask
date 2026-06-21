## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Fix XSS via Attribute Breakout in Event Handlers

**Vulnerability:** Malicious IDs could break out of `onclick` and `onchange` attributes even when escaped with `esc()`, because the browser decodes HTML entities like `&#39;` before executing JavaScript in inline handlers.

**Learning:** Standard HTML entity escaping is insufficient for data interpolated into `on*` event handler attributes.

**Prevention:** Pass `this` to event handlers instead of interpolated strings and retrieve IDs via `data-*` attributes or hidden inputs. Sanitize user-provided URLs using a `safeHref` utility.
