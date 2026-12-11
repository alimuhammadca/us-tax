# TaxBeans design system: analysis and recommendation (2026-12-11)

Analysis only; nothing in the application was changed. Specimens are in `design-system.html` (published page).
Statement screens and tax return forms keep their layout; the system covers what surrounds them and every input form.

## Today (measured)
- 204 distinct colours (79 greys, 47 blues, 23 reds); 90 text sizes on input forms; 29 corner radii; 27 shadows;
  8 button families; 215 of 317 components with private styles; no shared values in use.
- Three colour families mixed (the Figma set, Tailwind slate, Tailwind gray). The only theme variables declare a teal and
  a purple that match neither. Emerald appears because the component library is still on its default theme.
- Text "black" has 8 values, muted text 8, borders 6, error red 7; navy, indigo, blue and emerald all act as the accent.
- DM Sans + Sora fetched from Google at page load. Labels 12.8 px; notes 13.6 px at 2.56:1; boxes borderless at 1.05:1.
- Main action is navy in dialogs, a gradient pill for Compute, indigo for Reload, emerald on sign-in; Save is pale, Next solid.
- 135 rules remove the focus outline; 27 restore one.

## Colour (17 values)
| Role | Value | Contrast on white |
|---|---|---|
| Text | #0F172A | 17.9 |
| Text, secondary | #334155 | 10.4 |
| Notes and hints | #475569 | 7.6 |
| Placeholder | #64748B | 4.8 |
| Field border | #7C8BA1 | 3.5 |
| Card border | #CBD5E1 | - |
| Divider | #E2E8F0 | - |
| Page background | #F1F5F9 | - |
| Surface | #FFFFFF | - |
| Action | #3538CD | 8.1 |
| Action, hover | #2D31A6 | 10.0 |
| Action tint | #EEF2FF | - |
| Success / refund, tint | #166534, #DCFCE7 | 7.1 (6.5 on tint) |
| Caution, tint | #92400E, #FEF3C7 | 7.1 (6.4 on tint) |
| Error, tint | #B91C1C, #FEE2E2 | 6.5 (6.8 on tint, text #991B1B) |
- One action colour for everything pressable; navy is no longer an action colour; emerald, teal, purple removed.
- Meaning colours only for status. An amount owed is in normal text colour, not red. Colour is never the only signal.
- Alternatives for the action colour: blue #1D4ED8 (6.7:1, familiar, least distinctive); evergreen #0B6E4F (6.3:1, reads
  as money, but too close to the success green). Recommended: indigo.

## Typography
- Inter for everything, served with the app (one download; no third-party request from pages handling SSNs); tabular
  figures for money, slashed zero in identification fields. Alternative: keep DM Sans for text.
- Scale: display 30/36 700; screen title 24/32 700; section 18/26 600; sub-group 16/24 600; body and questions 16/24;
  label 14/20 600; note, hint, help 14/20; caption 12/16 (never for instructions).
- Changes: title 21.6 -> 24; section 15.7 -> 18; label 12.8 -> 14; typed text 14.4 -> 16; notes 13.6 -> 14; sidebar 12.8 -> 14.

## Spacing and shape
- Scale: 4, 8, 12, 16, 24, 32, 48, 64.
- Label to field 6; field to hint/error 6; question to question 24; card padding 24; section to section 32 (today 48);
  title to first section 24, no rule; last section to action bar 32.
- Radius: 4 tick boxes, 8 fields and buttons, 12 cards and dialogs, pill for status. Cards have a border, no shadow;
  only menus and dialogs float.
- Sizes: field and button height 40 (compact 32); smallest target 24; field width by content (money 160, date 160,
  ZIP 96, state 200, SSN 160, text 320); content column 840 maximum; sidebar 240.

## Components (each defined once)
Button (primary, secondary, quiet, danger; one primary per screen); text / money / date / SSN field; dropdown (same box);
Yes/No (one two-button control); tick box and radio (20 px, row clickable); field wrapper (label, optional mark, hint,
error, help); screen header; section card (never nested); sub-group heading; repeated item (summary line, Edit, Remove
with confirmation, Add at bottom); "less common" disclosure; from-your-documents block; result line; note (info, caution,
error, success); status mark and pill (four states, shape plus word); action bar; dialog (buttons named by action);
navigation item; help panel; empty state; form paper wrapper; table; document picker card; progress bar; saved indicator.

## Accessibility
WCAG 2.2 AA: text 4.5:1, borders and marks 3:1; one visible focus ring nothing may remove; text scales with the browser
setting and holds at 200% zoom; targets 24 px or more; real labels and announced errors; reduced motion honoured.

## How it is built
1. Three layers of named values: raw, role, per-component. Screens use roles only.
2. The component library's theme is fed from the same values (removes the default emerald).
3. Shared components for the repeated form patterns.
4. A style-guide page in the app, checked by screenshot.
5. A check that counts raw colours and sizes outside the values file; the count may only go down.
6. Moved over in passes: shell, shared form layout, then each form as it is redesigned.
Agrees with `us-tax-ui/UI-PRINCIPLES.md` (Indigo 700, Inter, 12/14/16/18/24/30, 4 px grid). To update there: it plans
phone layouts and a 720 px form column; the owner's direction is laptop only and this proposes 840. No dark mode at launch.

## Decisions for the owner
1. Action colour: indigo (recommended), blue or evergreen?
2. Typeface: Inter for everything (recommended), or keep DM Sans for text?
3. 16 px for questions and typed text, 14 for labels and notes?
4. Amount owed in normal text colour, red for errors only?
5. One logo drawing that works with the action colour (not designed here).
6. Dark mode later?
