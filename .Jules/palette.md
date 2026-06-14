## 2025-05-22 - Actionable Empty States
**Learning:** Empty states without a clear next step (Call-to-Action) can leave users feeling stuck. Providing a context-aware button (e.g., "Clear Filters" or "Add Item") improves flow and discoverability.
**Action:** Always include an optional action button in the `empty()` helper and use it to help users recover from zero-result states.

## 2025-05-22 - Contextual ARIA Labels for List Actions
**Learning:** Generic labels like "Edit" or "Delete" in a list are ambiguous for screen reader users. Including the item's title in the label (e.g., "ลบ การบ้านเลข") provides necessary context.
**Action:** Use template literals to inject item names into `aria-label` attributes for all repetitive action buttons.
