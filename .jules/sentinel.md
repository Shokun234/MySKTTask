## 2025-05-16 - Prevent URI-based XSS in External Links

**Vulnerability:**
The application rendered user-provided URLs (homework attachments and summary links) directly into `href` attributes without sanitizing the protocol. This allowed for Cross-Site Scripting (XSS) via `javascript:`, `data:`, and `vbscript:` URIs.

**Learning:**
Even if user input is HTML-escaped (`esc` function), malicious URI schemes can still execute code when the link is clicked. HTML entities in URI schemes are decoded by the browser before execution, making standard escaping insufficient.

**Prevention:**
Implement a centralized `safeHref` utility that blacklists dangerous protocols (`javascript:`, `data:`, `vbscript:`) by returning `#` for such inputs. Always wrap user-controlled URLs in both `safeHref()` for protocol safety and `esc()` for attribute safety before rendering them in the DOM.
