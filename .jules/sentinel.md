## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2026-06-02 - Comprehensive Security Hardening of Client-Side Logic

**Vulnerability:**
The application relied on hiding UI elements for authorization, leaving administrative functions (e.g., `deleteHomework`, `pullSheet`) accessible via the browser console. Additionally, user-provided URLs and IDs were rendered without protocol validation or sanitization, leading to potential protocol-based XSS.

**Learning:**
Security by obscurity is insufficient for client-side applications. Administrative functions must explicitly verify state (e.g., `isAdmin()`) regardless of UI visibility. Consistent use of sanitization helpers (`safeId`, `safeUrl`) is necessary to prevent attribute-breakout and protocol-injection XSS, especially when interpolating values into template strings used for dynamic HTML.

**Prevention:**
Implement an "Authorize-then-Execute" pattern in all mutation functions. Use centralized sanitization helpers for all dynamic attributes and ensure these helpers are accessible to the rendering logic (e.g., by exposing them to `window` if using inline handlers).
