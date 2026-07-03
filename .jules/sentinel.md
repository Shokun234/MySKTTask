## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-20 - Missing Authorization Guards and XSS in Links

**Vulnerability:**
Administrative functions (e.g., `deleteHomework`, `pushSheet`) lacked server-side-equivalent checks on the client, allowing execution via the console even if `adminMode` was false. Additionally, user-provided links in homework and summaries were not sanitized against `javascript:` protocols.

**Learning:**
Removing variables from the global scope via IIFE is insufficient if the functions themselves are still exposed to `window` for event handlers. Security-sensitive functions must explicitly verify authorization state internally.

**Prevention:**
Always implement `isAdmin()` checks at the entry point of sensitive functions and use a `safeHref` utility to sanitize all user-provided URLs before rendering them in `href` attributes.
