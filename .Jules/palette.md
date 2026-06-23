## 2026-06-23 - Global Exposure for Dynamic Event Handlers
**Learning:** In this application, the logic is encapsulated within an IIFE. When generating HTML strings for components like empty states or toasts that include `onclick` handlers, the referenced functions must be explicitly attached to the `window` object to be accessible from the global scope.
**Action:** Always ensure any internal function triggered by an inline HTML event handler is exposed via `window.functionName = functionName`.
