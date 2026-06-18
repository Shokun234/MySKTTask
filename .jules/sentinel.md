## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-22 - URI-based XSS Prevention
**Vulnerability:** User-controlled URLs in summary links and homework attachments could use `javascript:`, `data:`, or `vbscript:` protocols to execute arbitrary scripts when clicked.
**Learning:** Even with HTML entity escaping (`esc()`), malicious URIs in `href` attributes remain executable. Decoding of these entities by the browser before execution allows bypasses.
**Prevention:** Implement and use a `safeHref` utility that blacklists dangerous protocols and defaults to `#` for suspicious inputs before rendering any user-provided URL in an attribute context.
