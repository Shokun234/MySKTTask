## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-27 - URI-based XSS and Admin Auth Bypass via Console

**Vulnerability:** User-provided URLs (homework attachments and summary links) were rendered in `href` attributes using only HTML escaping, allowing `javascript:` URIs to execute arbitrary scripts. Additionally, administrative functions were accessible via the browser console despite the IIFE closure because they were explicitly exposed to `window` or lacked internal authorization checks.

**Learning:** `esc()` (HTML escaping) is insufficient for URL attributes as it doesn't filter dangerous protocols. Furthermore, encapsulating code in an IIFE doesn't protect against console execution if functions are exposed for HTML `onclick` handlers without internal `isAdmin()` guards.

**Prevention:** Always use a `safeHref()` utility to blacklist dangerous protocols (`javascript:`, `data:`, `vbscript:`) before escaping and rendering in `href`. Every state-modifying or administrative function must include a mandatory `if (!isAdmin()) return;` check at the very beginning.
