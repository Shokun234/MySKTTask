## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-07-02 - Secure URL Rendering and Administrative Guarding

**Vulnerability**
The application was susceptible to URI-based XSS (e.g., `javascript:` in attachments) and unauthorized state modification via the browser console for functions that lacked `isAdmin()` checks.

**Learning**
Simply escaping HTML (`esc()`) is insufficient for URL-based attributes like `href`. Malicious URI protocols can still execute script. Additionally, global functions exposed for event handlers must explicitly verify authorization state.

**Prevention**
Implemented a `safeHref()` utility to neutralize dangerous protocols. Combined it with `esc()` for defense-in-depth on attributes. Added `isAdmin()` guards to all state-modifying functions, using `openAdminPin()` for user-initiated flows to provide immediate feedback.
