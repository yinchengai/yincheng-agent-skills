# Accessible HTML Patterns

## Evidence

| Name | Ref or version | Issuer | Date | Scope | Status | Checked |
|---|---|---|---|---|---|---|
| frontend-contract.md in this skill | v1.0.1 | 银橙AI | 2026-12-18 | Landmark skeleton, CSS layers, breakpoints, defect fixes | Verified (package internal) | 2026-12-18 |
| Web Content Accessibility Guidelines 2.2 | WCAG 2.2 | W3C | not re-read this session | Perceivable, operable, understandable, robust criteria | Name-level only | 2026-12-18 |
| Accessible name and description computation | ARIA specification | W3C | not re-read this session | Names for controls, landmarks and widgets | Name-level only | 2026-12-18 |

## 1. Page-level skeleton

Every page starts with a skip link as the first focusable element, one banner header, primary navigation, exactly one main element, complementary sections only when meaningful, and one contentinfo footer. The page title states the page's purpose before the site name. The document language attribute matches the primary language. Heading levels start at h1 and do not skip; a heading is never chosen for its font size.

```html
<a class="skip-link" href="#main">Skip to main content</a>
<header><nav aria-label="Primary">...</nav></header>
<main id="main">
  <h1>Page title</h1>
  <section aria-labelledby="pricing-heading">
    <h2 id="pricing-heading">Pricing</h2>
  </section>
</main>
<footer>...</footer>
```

## 2. Controls, forms and states

Links navigate; buttons trigger actions. Do not attach click handlers to generic containers. Every input has a visible label associated by for/id; placeholder text is not a label. Error messages appear next to the field, use `aria-describedby` to link the message and `aria-invalid="true"` on the field, and keep focus on or return focus to the first invalid field after submit. Disabled controls need a reason visible before the action, not only tooltip text. Icon-only buttons carry an accessible name via visibly hidden text or aria-label.

## 3. Keyboard, focus and motion

All interactive elements reachable by Tab follow DOM order; a visible focus ring remains on every control and is not removed by outline: none without a replacement. Modals trap focus while open, close on Escape and restore focus to the opener. Custom menus support arrow keys, Home/End and Escape. Content that moves or auto-advances can pause, and `prefers-reduced-motion` turns off non-essential motion. Text and essential graphics meet the 4.5:1 and 3:1 contrast thresholds; never rely on color alone to signal state.

## Worked Example

A pricing page with three plan cards. The cards are not clickable divs; each has a heading and a real button or link with the plan name in its accessible name. The monthly/annual toggle is a two-button group with `aria-pressed` or a checkbox with a real label. Keyboard order goes skip link, logo, nav links, toggle, plan actions, footer links. In the first test, the focus ring was invisible on the highlighted plan because outline: none was set; adding a 2 px outline with offset restores it. The form's error summary is linked to the invalid email field and receives focus on submit.

## Common Misjudgments

1. Using placeholder text as the field label. Once typing starts the label disappears, screen reader users lose context and error messages have nothing to associate with.
2. Putting aria-label on a div and calling it a button. Without role, tabindex and keyboard handling it is not a control; use the native element first.
3. Removing focus outlines globally for aesthetics. Keyboard and low-vision users cannot see where they are; replace the default with a clearly visible custom ring.
4. Adding alt text to decorative background shapes. Decorative images take empty alt so screen readers skip them; meaningful images describe purpose, not visual appearance.
5. Making a modal by absolute positioning without focus management. Keyboard focus stays behind the overlay and screen readers continue reading the hidden page.
6. Relying on color alone for errors, required fields or chart series. Add text, icons or patterns so color-blind users get the same information.
7. Testing only with an automated checker. Automated rules catch a minority of issues; complete a keyboard walkthrough and a screen-reader pass on the key flow.
