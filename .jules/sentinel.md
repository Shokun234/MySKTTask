## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-07-06 - Defense-in-Depth for Client-Side Actions and URLs

**Vulnerability:** Administrative functions (e.g., delete, save, push) were accessible via the browser console or direct function calls without internal authorization checks. User-provided URLs in attachments and summaries were vulnerable to URI-based XSS (e.g., `javascript:` protocols).

**Learning:** UI-level "hiding" of buttons is insufficient for security; state-modifying functions must explicitly check the authorization state (`isAdmin()`) internally. Standard HTML escaping (`esc`) does not prevent URI-based XSS, requiring a dedicated protocol filter (`safeHref`).

**Prevention:** Implement mandatory `isAdmin()` guards at the start of all administrative functions. Use a `safeHref` utility to blacklist dangerous protocols for all user-controllable `href` and `src` attributes.
