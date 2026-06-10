## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Attribute Breakout XSS via HTML Entity Decoding

**Vulnerability:** Cross-Site Scripting (XSS) in inline event handlers (`onclick`, `onchange`) by breaking out of string literals, even when using HTML escaping for single quotes.

**Learning:** Browsers decode HTML entities (like `&#39;`) in attribute values *before* passing the string to the JavaScript engine. This means escaping `'` as `&#39;` in an `onclick` attribute does not prevent breakout if an attacker can control the content of the string literal.

**Prevention:** Avoid interpolating user-controlled data directly into inline event handler strings. Use DOM properties (like `dataset`) or hidden inputs to store data, and retrieve it within the handler using `this.closest()` or similar lookups. Additionally, always sanitize user-provided URLs using a whitelist/blacklist of protocols (e.g., blocking `javascript:`) before rendering them in `href` attributes.
