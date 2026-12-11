# Clean hydrogen production credit (Form 7210)

- Tab: taxpayer | Section: Deductions | Form id: `clean-hydrogen-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-clean-hydrogen-credit.component.ts:69 (template 69-252; help and rate tiers in data/clean-hydrogen-credit-help.ts)`
- Spouse copy: `clean-hydrogen-credit-spouse` - Same component with 'your spouse' wording ('Did your spouse produce qualified clean hydrogen in 2026 at a facility your spouse owns?', title 'Clean hydrogen production credit (spouse)'). Seen. It doubles a sidebar entry that almost no household will ever use.
- Purpose: For someone who owns a plant that makes hydrogen fuel in a clean way: tell us about the plant and how many kilograms it made, and we work out the credit.
- Who needs it: Owners of an industrial clean-hydrogen production facility who report it on their personal return - very rare (effectively never for an ordinary filer).
- Proposed name: **Clean hydrogen production (business credit)** - For owners of a clean-hydrogen plant only.
- Placement: move out of the default Deductions list into an on-request 'Business and energy production credits' group (with Carbon oxide sequestration and Advanced manufacturing production, which share its layout); no spouse entry unless chosen.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Clean two-column grid and a visible result line. But 460 px boxes for a date, a latitude and a kilogram count (S15), full-width card (S2), dates shown as 'YYYY-MM-DD' (S15 wants MM/DD/YYYY), an oversized bold sub-heading, pale note about Form 7220. |
| language | 3 | Appropriate for a plant operator ('kg CO2e per kg', 'placed in service', 'prevailing wage and apprenticeship'), though 'Owner's TIN', 'DOE control number (if any)' and '6a.' line prefixes are form-speak, and 'the application doesn't prepare them' reads as an apology. |
| sections | 3 | One card per facility is right; inside it, five different topics run together with a single sub-heading. |
| flow | 3 | Follows the paper form. The owner fields ('Owner's name, if not you') sit in the middle although the gate already asked about 'a facility you own'. |
| speed | 3 | About 12 typed values per facility, all of which come from the operator's own records; nothing can be prefilled. Acceptable for the audience. |
| relevance | 1 | Shown to every filer and spouse in an alphabetical list, between 'Carbon oxide sequestration credit' and 'Clean vehicle credit' - the clearest case in this batch of a form that should not be visible. |
| consistency | 3 | Follows the house pattern (frame, Clear / Remove, save-partial, result line). Differences: 2-column grid; sub-title as an unstyled <p>; third latitude/longitude implementation; two unrelated fields share one help topic ('emissionsValue' on the DOE number, 'bonds' on capital additions). |

## Today

A two-line intro and one boxed question, 'Did you produce qualified clean hydrogen in 2026 at a facility you own?' (first question y=346). Yes adds a 'Facility 1' card of about 1,010 px with 18 controls in two 460 px columns: a full-width 'Address and name or description of the facility', latitude and longitude, two dates with a 'YYYY-MM-DD' placeholder, an emissions rate typed as text, a DOE control number, the owner's name and TIN, a yes/no on wage and apprenticeship rules, four kilogram boxes labelled '6a.' to '6d.' with dollar rates, two financing amounts, and a yes/no to have the credit paid out. Each field has its own help icon (19). A per-facility result line 'Credit (Form 7210 line 12): $...' closes the card. For its expert audience the form is orderly; the problem is that every filer sees it in the list.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | One yes/no in a card with Clear (S10). The question itself is clear to a producer. |
| Facility N (repeated) | gate = Yes; first facility added automatically | 18 | Identity, dates, emissions, owner, wage rule, four production tiers, financing, payout election, result line. Sub-heading 'Kilograms of qualified clean hydrogen produced in 2026, by emissions rate' is larger than the field labels. |

Counts: sections 2, questions default 1, questions all open 19, help icons 19, notes 3, words all open 254, height default px 856, height expanded px 1659, first question y px 346

## Findings

- **[High / relevance / effort M]** 'Clean hydrogen production credit (Form 7210)' is in every filer's Deductions list, on both the family head and spouse tabs.
  - Evidence: shell.component.ts:1095-1096; sidebar in clean-hydrogen-credit-taxpayer.expanded.t1.png
  - Recommendation: Remove from the default list. Offer it only when the user ticks it in 'Select tax scenarios' or picks it from a 'Business and energy production credits' chooser shown to people with a business. (S7, S6)
- **[Medium / relevance / effort S]** Gate says 'at a facility you own', yet each facility asks 'Owner's name, if not you' and 'Owner's TIN'.
  - Evidence: form-clean-hydrogen-credit.component.ts:152-171; expanded.t1.png y=878-935
  - Recommendation: Ask 'Do you own this facility yourself?' and show the two owner boxes only on No, or move them to a closed 'less common' block. (S6, S11)
- **[Medium / layout / effort S]** Dates show the placeholder 'YYYY-MM-DD'; every box is 460 px (latitude, kilograms, dates alike); the emissions rate is a free-text box with 'e.g. 0.30'.
  - Evidence: expanded.t1.png y=740-860; metrics controlWidths 460 x13
  - Recommendation: MM/DD/YYYY dates at 160 px, numeric boxes at 160 px with the unit shown after the box (kg, kg CO2e per kg). (S15, S16)
- **[Medium / language / effort M]** Production tiers are labelled with form line letters and rates: '6a. Less than 0.45 kg of CO2e per kg ($0.637 a kg)', '6b. 0.45 to less than 1.5 kg ($0.213 a kg)', '6c. ...', '6d. 2.5 to not greater than 4.0 kg ($0.127 a kg)'. The user already typed the facility's emissions rate above, which decides the tier.
  - Evidence: form-clean-hydrogen-credit.component.ts:176-186; expanded.t1.png y=1093-1210
  - Recommendation: Ask 'Kilograms produced in 2026' once and place them in the tier from the emissions rate; keep the four boxes only for a facility whose rate changed during the year (a closed option). Verify with the form instructions first. (S26, S14)
- **[Medium / language / effort S]** 'Form 7220 (Prevailing Wage and Apprenticeship (PWA) Verification and Corrections) and a statement for this facility must be attached - the application doesn't prepare them.' in pale grey.
  - Evidence: form-clean-hydrogen-credit.component.ts:173; expanded.t1.png y=1013-1040
  - Recommendation: Normal contrast, and say what to do: 'You must add Form 7220 and a statement yourself before filing - TaxBeans does not create them.' Repeat it in the filing checklist. (S22, S21, S24)
- **[Low / sections / effort S]** One card runs identity, dates, emissions, owner, wage rule, production, financing and payout with a single sub-heading ('Kilograms of qualified clean hydrogen produced in 2026, by emissions rate') that is larger and bolder than anything else in the card.
  - Evidence: expanded.t1.png y=1060; styles: p.sub-title has no component style
  - Recommendation: Four small sub-groups with the standard heading: The facility / Production in 2026 / Financing / How you want the credit. (S10, S19)
- **[Low / accessibility / effort S]** 19 help icons for 19 controls; 'Latitude' and 'Longitude' share one topic, 'DOE control number' opens the emissions help, 'Additions to the facility's capital account' opens the bond help - 19 extra Tab stops.
  - Evidence: template :103-196
  - Recommendation: One help per sub-group. (S21, S25)
- **[Low / validation / effort S]** The result line 'Credit (Form 7210 line 12): $...' is good, but it is the last line of a 1,000 px card and there is no total across facilities.
  - Evidence: template :198
  - Recommendation: Keep per-facility results and add a page total in the sticky bar. (S13, S4)

## Proposed form

1. **Opening question (no card)** - shown when: the user chose this credit in a scenarios / business-credits chooser; never listed by default
   - Do you own a plant that produced clean hydrogen in 2026? (Yes / No)
2. **Facility card - The facility** - shown when: step 1 = Yes
   - Facility name and address
   - Latitude / Longitude
   - Date construction began
   - Date the facility started operating
   - Do you own this facility yourself? (No opens owner's name and tax ID)
   - _Card title becomes the facility name; finished cards collapse to a summary with the credit amount._
3. **Facility card - Production in 2026** - shown when: inside the card
   - Emissions rate (kg CO2e per kg of hydrogen)
   - Department of Energy control number (optional)
   - Kilograms produced in 2026 (one box; four tier boxes only if the rate changed during the year)
   - Were the workers who built the facility paid prevailing wages, with the required apprentices?
   - _Form 7220 reminder appears on Yes._
4. **Facility card - Financing and payout** - shown when: inside the card
   - Was the facility financed with tax-exempt bonds? (Yes opens: bond proceeds used / total cost added to the facility's books)
   - Do you want the credit paid to you instead of used against your tax? (Yes opens: IRS registration number for 2026)
   - _Result line: 'Estimated credit for this facility: $x'._
5. **Add another facility / total** - shown when: after the first card
   - _Total across facilities in the sticky bar._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you produce qualified clean hydrogen in 2026 at a facility you own? | Do you own a plant that produced clean hydrogen in 2026? | Shorter; 'qualified' is decided by the answers. |
| Address and name or description of the facility | Facility name and address | Plain. |
| Date placed in service | Date the facility started operating | Plain; IRS term in help. |
| Emissions value or rate (kg CO2e per kg) | Emissions rate - kg of CO2e for each kg of hydrogen | Reads as a sentence. |
| DOE control number (if any) | Department of Energy control number (optional) | Spell out; standard 'optional' marker. |
| Owner's name, if not you | Owner's name (only if someone else owns the facility) | Clear condition. |
| Owner's TIN | Owner's tax ID number | No acronym. |
| Does the facility meet the prevailing wage and apprenticeship requirements (the increased credit amount)? | Were the workers who built the facility paid prevailing wages, with the required apprentices? (This gives the full credit - 5 times the base amount.) | Says what it means and why it matters; check the multiple against the instructions. |
| 6a. Less than 0.45 kg of CO2e per kg ($0.637 a kg) | Kilograms produced at under 0.45 kg CO2e per kg | Drop the line letter; rate goes to the result line. |
| Additions to the facility's capital account | Total cost added to the facility's books (used to limit the bond reduction) | Says why it is asked. |
| Credit (Form 7210 line 12): $... | Estimated credit for this facility: $... | Plain result; line number in muted text. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for each kilogram of clean hydrogen produced in 2026 at a facility you own - the cleaner the process, the larger the credit. You can choose to have the credit paid out, even with no tax to offset. One entry for each facility. | shorten | A credit for each kilogram of clean hydrogen your plant produced in 2026. Add each facility. |
| Form 7220 (Prevailing Wage and Apprenticeship (PWA) Verification and Corrections) and a statement for this facility must be attached - the application doesn't prepare them. | shorten | You must add Form 7220 and a statement for this facility yourself before filing - TaxBeans does not create them. |
| Kilograms of qualified clean hydrogen produced in 2026, by emissions rate | keep | Production in 2026 (as a standard sub-heading) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form and its spouse copy (sidebar) | the user has not picked it in Select tax scenarios or a business-credits chooser | tax-scenarios-select (Get started); business-income-* existence |
| Owner's name and TIN | the user owns the facility | new yes/no in the card (today implied by the gate wording) |
| Bond proceeds and capital-account boxes | no tax-exempt bond financing | new yes/no in the card |
| Four tier boxes | one emissions rate for the whole year | emissions rate typed on the card (needs owner / IRS confirmation) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Prevailing wage and apprenticeship / Form 7220 | Carbon oxide sequestration credit, Advanced manufacturing production credit, Alternative fuel refueling credit (same requirement) | Each facility (cannot be shared), but one wording and one help text across the four forms |
| Elective payment and IRS registration number | Other energy credits with elective payment; General business credit | Per facility; one wording |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Facility identity, coordinates, dates, DOE number | Last year's entry when the 2025 return was prepared here | Carried forward: 'Same facility as last year - check' |
| Tier placement of kilograms | Emissions rate on the same card | Stated in the result line: 'Rate tier: under 0.45 - $0.637 a kg' |

## Input speed

- Typical user: An owner-operator with one facility (estimate - no real user data)
- Today: Estimate: 3 yes/no clicks, about 12 typed values, 19 Tab stops on help icons, 2 screens scrolled
- After: Estimate: 4 yes/no clicks, about 9 typed values, 1.5 screens; next year mostly carried forward
- Biggest saving: For everyone else: not seeing the form at all.

## Quick wins

- MM/DD/YYYY date placeholder and narrower numeric boxes.
- Normal contrast and clearer wording for the Form 7220 note.
- Standard sub-heading style; add sub-headings for the facility, production, financing.
- One help icon per sub-group.
- Spell out 'TIN' and 'DOE'.

## Bigger changes

- List the form only on request.
- One kilogram box placed by the emissions rate (if the IRS rules allow).
- Owner and bond questions behind their own yes/no.
- Carry the facility forward from year to year.

## Questions for the owner

- May industrial credits such as this one be removed from the default sidebar and offered only through 'Select tax scenarios'? Example: a teacher with one Form W-2 would no longer scroll past 'Clean hydrogen production credit'.
- Can a facility have production in more than one emissions tier in the same year? If not, one kilogram box is enough.

## Possible defects

- p.sub-title is not styled in this component, so the production heading renders at body size and bold, larger than section labels (seen).
- 'DOE control number' help icon opens the emissions-value help; 'Additions to the facility's capital account' opens the bond help (from code :147, :195) - may be intended, reads as a mismatch.
- Date inputs show 'YYYY-MM-DD' while the standard and other screens use MM/DD/YYYY (seen; shared app-date-input, so likely wider than this form).

## Suggestions for the standard

- A rule for where rare business / industrial forms live (on request only).
- One shared latitude / longitude control and one shared wording for prevailing-wage and elective-payment questions.
- A unit shown after numeric boxes that are not money (kg, months, %).

## Tax wording to verify

- 'Qualified clean hydrogen' has statutory conditions (lifecycle emissions not above 4 kg CO2e per kg, produced in the United States, verified by an unrelated party); dropping 'qualified' from the gate is safe only if help keeps them.
- My '5 times the base amount' gloss for the prevailing-wage rule must be checked against the Form 7210 instructions before use.
- Whether the credit is still available for facilities whose construction begins after a statutory cut-off date under current law was not checked; the form asks the construction date, so a rule may already exist in compute.
- Collapsing four tier boxes into one assumes a single emissions rate per facility per year - not verified.
- Rates per kilogram ($0.637 etc.) are quoted from the screen, not checked against IRS figures for 2026.

## Not checked

- The lower part of the facility card (financing, payout election, result line, Add a facility): from code, not viewed in the second tile.
- Help text not read; yamls/7210-clean-hydrogen-credit-*.yaml not compared.
- Validation behaviour of latitude / longitude and dates.
- Word count is an estimate from 1,421 measured characters.

