## 2025-05-14 - Interactive Toasts for Immediate Feedback
**Learning:** Providing an immediate "Undo" button within the success toast of a destructive or reversible action is significantly more discoverable and pleasant than directing users to an "Admin" or "Toolbar" menu. It reduces the cognitive load of fixing mistakes.
**Action:** When implementing toasts for reversible actions (like marking a task as done or deleting an item), always include a functional action button in the toast if possible.

## 2025-05-14 - Semantic Interactivity for Divs
**Learning:** In simple JS/HTML apps, developers often use `onclick` on `div` elements. This breaks keyboard navigation. Adding `role="button"`, `tabindex="0"`, and an `onkeydown` listener for Enter/Space makes these elements accessible without a full refactor to semantic `<button>` tags which might break existing layout.
**Action:** Always audit interactive `div` or `span` elements and apply proper ARIA roles and keyboard support.
## 2025-05-15 - Improved Admin Security and Access Control

**Learning/Action**
Encapsulated app logic in an IIFE to prevent console-based state manipulation. This improves security by ensuring that internal flags like `adminMode` cannot be accessed or modified by end-users.

## 2025-05-14 - Visual Noise Reduction via Conditional Badges
**Learning:** Constant "0" badges in navigation items create visual clutter and can be perceived as an "error" or a "missing piece" by users. Hiding the badge entirely when there are no items (count is 0) improves focus and makes the interface feel cleaner.
**Action:** When implementing badges for task lists or notifications, ensure they are conditionally rendered or hidden when the count is zero.

## 2025-05-15 - Contextual Empty States
**Learning:** An "empty state" is a lost opportunity if it doesn't provide a clear path forward. Adding a CTA button (e.g., "Sync Now", "Clear Filters") directly within the empty state container significantly improves UX flow compared to just showing a message.
**Action:** Always provide a contextual CTA button in empty states to guide the user's next action.

## 2025-05-15 - Accessible Dense Data (Calendar)
**Learning:** Visual-heavy components like calendars are often opaque to screen readers. Providing a detailed `aria-label` for each interactive date cell (e.g., "May 15: 2 tasks, 1 event") makes the UI navigable and informative for all users.
**Action:** Ensure grid-based or dense visual components have descriptive, dynamic ARIA labels for their interactive elements.
