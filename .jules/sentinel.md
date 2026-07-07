## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Authorization Persistence for Globalized Functions

**Vulnerability:** Broken Access Control via Browser Console.

**Learning:** Functions defined within an IIFE but explicitly exposed to the `window` object (to support HTML `onclick` handlers) remain accessible to the user via the developer console. Even if the UI hides admin buttons, the underlying functions can still be executed without internal authorization checks.

**Prevention:** Every state-modifying function exposed to the global scope must include an internal `if (!isAdmin())` guard at its entry point, regardless of its visibility in the UI.
