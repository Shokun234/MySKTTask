## 2025-05-15 - Prevent Admin Mode Bypass via Console

**Learning**
Clientside global variables like `adminMode` can be easily manipulated by users through the browser's developer console, allowing them to bypass simple authentication checks.

**Action**
Encapsulated the entire application logic within an Immediately Invoked Function Expression (IIFE) to remove sensitive variables from the global scope. Explicitly exposed only the necessary functions to the `window` object that are required for HTML event handlers and testing.

## 2025-05-16 - Defense in Depth for Global Functions

**Vulnerability**
Even when logic is wrapped in an IIFE, functions explicitly exposed to `window` (e.g., `window.saveHomework`) remain accessible via the console and can bypass UI-level restrictions.

**Learning**
Client-side security requires redundant checks at the function level. Relying solely on "hiding" UI elements is insufficient because the underlying API (global functions) remains exposed.

**Prevention**
Implement `isAdmin()` guards at the beginning of every state-modifying function, even those intended for admin-only use via the UI.
