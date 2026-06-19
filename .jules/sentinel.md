## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-19 - Mandatory Client-Side Authorization & URL Sanitization

**Vulnerability**
Exposed administrative functions (e.g., `deleteHomework`, `saveHomework`) lacked internal authorization checks, allowing execution via console despite UI-level restrictions. Additionally, user-controlled URLs in attachments and summaries permitted URI-based XSS (e.g., `javascript:`).

**Learning**
UI-level hiding of elements (`.admin-only`) and logic encapsulation are insufficient if terminal functions remain unprotected. Security must be enforced at the function entry point. Trusting user-provided URLs without protocol blacklisting is a common XSS vector.

**Prevention**
Implement mandatory `if (!isAdmin()) return;` guards at the entry point of all state-modifying or sensitive functions. Sanitize all rendered `href` attributes using a protocol-aware `safeHref` utility that blacklists dangerous schemes and defaults to `#`.
