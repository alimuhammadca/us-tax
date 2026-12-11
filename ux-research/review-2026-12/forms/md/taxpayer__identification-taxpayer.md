# Identification

- Tab: taxpayer | Section: Personal | Form id: `identification-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-identification-taxpayer.component.ts:24 (template 26-243, help texts 466-560; shell.component.ts:431, sidebar item :956)`
- Spouse copy: `identification-spouse (form-identification-spouse.component.ts)` - Same eleven boxes with every label prefixed for the spouse, inconsistently: 'Spouse's first name *', 'Spouse middle initial' (no possessive), 'Spouse's Occupation *' (capital O), 'Spouse's date of death (if your spouse has died)' (the family-head label says '(final return only)'). It is the screen every click on the Spouse tab lands on, and the screen 'Add spouse' opens (screens/shell/person-tabs.spouse-added.png). Saving a first name here renames the tab from 'Spouse' to that name.
- Purpose: Your name, Social Security number, date of birth and job, as they must appear at the top of your tax return.
- Who needs it: Everyone - common. Three of the eleven questions (Social Security card 'not valid for employment', citizenship status, combat zone) matter to few people; date of death applies to a return filed for someone who died (very rare).
- Proposed name: **About you** - Your name, Social Security number, date of birth and occupation for the top of your return.
- Placement: stay in Personal as the first screen, renamed 'About you'; merge Address into it as a second group (one 'About you' page) - reason: both are short, both come from the same documents, and the checklist can then show one row per person

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Compact, first box at 211 px, clean two-column rows. But widths ignore content (Middle initial 191 px for one letter, IP PIN 487 px for six digits, Occupation 993 px, 1,473 px at 1920), boxes are borderless grey fills, and help icons sit up to 480 px from their label. |
| language | 3 | Core labels are plain. Weak: 'Identification' as a title, 'Date of death (final return only)', 'qualified alien', 'IP PIN' with no hint that most people have none; date format shown as YYYY-MM-DD. |
| sections | 2 | No visible sections; common and very rare items are interleaved (date of death beside date of birth; IP PIN beside SSN). |
| flow | 3 | Name, SSN, birth date, occupation is the natural order. The three Yes/No questions at the end are unrelated to each other and to identity; the combat-zone one belongs with income. |
| speed | 3 | Six typed boxes for a typical user, pre-filled if last year's return was uploaded. Cost comes from reading five boxes/questions that do not apply and from the masked date of birth. |
| relevance | 2 | Date of death, IP PIN, 'Not valid for employment', citizenship status and combat zone are shown to everyone with equal weight; none is gated or tucked away. |
| consistency | 2 | Section header hidden here but shown on Filing status/Digital assets; no max width here, 920 px there; tiny native radios; grey borderless inputs; date order differs from US habit and from the standard (S15-S17). |

## Today

A card titled 'Identification' with a one-line grey note, then eleven boxes with no section heading (the section title 'Taxpayer identity' and its Clear link exist in the page but are hidden by a style). Row 1: First name, Middle initial, Last name. Row 2: 'Social Security Number (SSN) or ITIN *' and 'Identity Protection PIN (IP PIN)', each 487 px wide. Row 3: 'Date of birth *' (shown as dots with an eye icon) and 'Date of death (final return only)'. Row 4: 'Occupation *' across the full 993 px. Then three Yes/No questions with small radios: 'Does your Social Security card say "Not valid for employment"?', 'Are you a U.S. citizen, U.S. national or qualified alien?', 'Did you serve in a combat zone during 2026?'. Every box has a green (i) help icon at the far right edge of its column. Prev / Save / Next at the bottom of an 899 px page.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (hidden title: 'Taxpayer identity') | always | 11 | One flat run. No grouping between identity, rare identity items and the three status questions. |

Counts: sections 1, questions default 11, questions all open 11, help icons 11, notes 1, words all open 95, height default px 899, height expanded px 899, first question y px 211

## Findings

- **[High / relevance / effort S]** Rare items are presented to everyone, inline with the basics: 'Date of death (final return only)' sits beside 'Date of birth'; 'Identity Protection PIN (IP PIN)' beside the SSN; then 'Does your Social Security card say "Not valid for employment"?', 'Are you a U.S. citizen, U.S. national or qualified alien?', 'Did you serve in a combat zone during 2026?'.
  - Evidence: screens/personal/identification-taxpayer.expanded.png; template lines 139-240; personal.md PE-16
  - Recommendation: Keep five basics on screen (name, SSN, date of birth, occupation). Put the rest behind one closed 'Other / less common situations' group, each as a question ('Did the IRS send you a 6-digit Identity Protection PIN?'). (S6, S7, S11)
- **[Medium / relevance / effort S]** 'Did you serve in a combat zone during 2026?' is asked of every filer here, again as the tax-scenario card 'I served in a combat zone', and the Combat pay form has its own gate.
  - Evidence: template lines 224-240; tiles/forms/start_personal/tax-scenarios-select.default.t5.png
  - Recommendation: Ask once, on the situations screen; remove it from this screen (or show it only when 'I'm in the U.S. Armed Forces' was ticked). (S7, S8)
- **[Medium / layout / effort S]** Box widths do not follow content: Middle initial 191 px for one letter (maxlength 1); SSN and IP PIN 487 px each (9 and 6 digits); Occupation 993 px (1,473 px at 1920 px wide); First and Last name 381 px.
  - Evidence: data/metrics/identification-taxpayer.default.json controlWidths 381x2 | 447x2 | 487x2 | 191x1 | 993x1; .w1920 573/687/727/287/1473
  - Recommendation: Reading column of about 800 px; widths by content: names 320, initial 56-64, SSN 160, IP PIN 120, date 160, occupation 320. (S2, S15)
- **[Low / defect / effort S]** The section title 'Taxpayer identity' and its 'Clear' button are in the page but hidden with display:none, so the form has no heading under the page title and no way to clear, while sibling forms show both. Screen readers skip it too (display none).
  - Evidence: form-identification-taxpayer.component.ts:286-288; visual_personal VP-2
  - Recommendation: Decide once: with the standard (no card for a single group) remove the hidden markup; if groups are introduced, show plain sub-headings ('Your name', 'Your numbers'). (S10)
- **[Medium / speed / effort M]** Date of birth is masked like a password (dots) with an eye icon, and the placeholder/format is YYYY-MM-DD. A user typing their birthday cannot see what they typed unless they find the eye, and must type year first.
  - Evidence: screenshot (dots in Date of birth); template lines 118-137 [masked]; help text 'Type the 8 digits (year, month, day...)'
  - Recommendation: Show the date while typing in MM/DD/YYYY; mask it only when displayed again after saving if privacy is wanted. Keep the SSN masked with show/hide. (S15, S25)
- **[Medium / language / effort S]** 'Date of death (final return only)' - a living filer reads 'final return' and wonders whether this is their final return; 'qualified alien' and 'U.S. national' are unexplained in view; 'Identification' as a page title sounds like an ID check.
  - Evidence: template lines 141, 209
  - Recommendation: Title 'About you'. Rare question: 'Are you filing this return for someone who has died?' -> date. Citizenship: 'Are you a U.S. citizen?' Yes / No, then 'Which describes you?' for No. (S14, S20)
- **[Low / relevance / effort S]** 'Occupation *' is required and blocks 'Done' on the checklist. On Form 1040 the occupation sits beside the signature; it is not needed to work out the tax.
  - Evidence: template line 180-186; utils/personal-requirements.ts:41-42
  - Recommendation: Keep it but mark it as needed for filing, not for working out the return; pre-fill from last year's return (it is printed there) and from the W-2-based default 'Employee' only if the user accepts. (S18, S26)
- **[Medium / consistency / effort M]** Inputs are grey fills with a transparent border (#F9FAFB, border rgba(0,0,0,0)) 41 px high; date boxes have a white calendar button attached; radios are 13 px native; labels are 12.8 px grey (#475569) while the question labels on other screens are 16 px black.
  - Evidence: metrics controls borderColor rgba(0, 0, 0, 0), background rgb(249, 250, 251); labelFontSizes 12.8x8 | 16x3
  - Recommendation: One input kit: 1 px visible border, white fill, 40 px; one label size; segmented Yes/No. (S16, S17, S19)
- **[Low / layout / effort S]** Each help (i) is pinned to the right end of its column - 350-480 px from short labels like 'City' or 'First name *' - and coloured green (success colour). The SSN row has two icons (eye, help) floating at the far right of the label line, not in the box.
  - Evidence: screenshot; metrics help iconStyles 16x16 rgb(5, 150, 105)
  - Recommendation: Help icon directly after the label text, neutral colour; show/hide control inside the box. (S14, S16)
- **[Medium / validation / effort M]** Good: format errors appear on leaving the box; partial save is allowed with 'Saved. Some required fields are not completed yet: ...'. Gaps: required is marked only with '*' and no legend; the SSN is not checked against the spouse's or a dependent's SSN on this screen; names are not checked for characters the IRS rejects.
  - Evidence: template error divs; utils/saved-status.ts
  - Recommendation: Add duplicate-SSN and name-character checks at the field; say '(optional)' on Middle initial and IP PIN instead of starring the others only. (S18, S23)
- **[Low / prefill / effort S]** The first name typed here becomes the person-tab label (until then the tab reads 'Family Head'), but the screen does not show which person it is about; on the spouse tab the same layout appears with only label prefixes to tell them apart.
  - Evidence: shell.component.ts:2518-2520; screens/shell/person-tabs.spouse-added.png
  - Recommendation: Page frame shows the person: 'About you' / 'About your spouse, Maria'. Tab reads 'You' until a name exists. (S1, S20)
- **[Medium / accessibility / effort S]** Yes/No radio groups are plain divs with an id; the question is a <label> with no 'for' and the group has no role or name, so a screen reader announces 'Yes, radio button' without the question (the Filing status screen does this properly with role=radiogroup). Help icons are <i role=button> with click-only handlers. Note text #7B8087 on white is about 4.0:1.
  - Evidence: template lines 190-240 vs filing-status template 161
  - Recommendation: Use fieldset/legend or role=radiogroup with aria-labelledby on every Yes/No; real buttons for help; darker note colour. (S22, S25)
- **[Low / other / effort M]** Field ids leak old names into the page and saved data: 'servedInCombatZone2025' while the question says 2026; the spouse form's first-name id is 'spouseFirstNamefirstName'. Not visible, but the checklist and messages build labels from such keys.
  - Evidence: template line 229; form-identification-spouse.component.ts:44-49; utils/personal-requirements.ts:43
  - Recommendation: Rename when the form is rebuilt; keep user-visible labels independent of field keys.
- **[Low / other / effort S]** Missing for a complete Form 1040 header: name suffix (Jr., Sr., III) has no box (the user must guess to put it in Last name); nothing about 'someone can claim you as a dependent' or blindness/age 65 (age is derived from date of birth - good - but blindness is asked elsewhere).
  - Evidence: template (no suffix field)
  - Recommendation: Add an optional Suffix box (64 px) and state where blindness and 'can be claimed as a dependent' are asked, or bring those two Yes/No questions here under 'less common'. (S8)

## Proposed form

1. **What we copied** - shown when: last year's return was uploaded or carried over
   - (banner) We filled this in from your 2025 return. Check it and add your date of birth.
   - _Pre-filled boxes carry a small source tag until saved._
2. **Your name** - shown when: always
   - First name
   - Middle initial (optional)
   - Last name
   - Suffix (optional)
   - _One row: 320 / 64 / 320 / 64 px._
3. **Your details** - shown when: always
   - Social Security number (or ITIN)
   - Date of birth (MM/DD/YYYY)
   - Your job or occupation
   - _SSN 160 px masked with show/hide; date 160 px visible while typing; occupation 320 px._
4. **Other / less common situations** - shown when: closed disclosure at the end; opens automatically if any answer inside is already Yes
   - Did the IRS send you a 6-digit Identity Protection PIN? -> PIN
   - Are you a U.S. citizen? -> if No: which describes you
   - Does your Social Security card say 'Not valid for employment'?
   - Are you filing this return for someone who has died? -> date of death
   - _Each Yes/No is the segmented control. Citizenship could be promoted out of this group if the owner wants everyone to answer it (it affects refundable credits from 2026)._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Identification (title, sidebar) | About you | Plain; pairs with 'About your spouse'. |
| Enter your details exactly as they appear on your Social Security card. They go at the top of your Form 1040. | Type your name exactly as it is on your Social Security card. | One instruction that changes what the user types. |
| Social Security Number (SSN) or ITIN * | Social Security number (or ITIN) | Sentence case; ITIN explained in help. |
| Identity Protection PIN (IP PIN) | Did the IRS send you a 6-digit Identity Protection PIN? (Yes shows the box) | Most people have none; a question avoids confusion with other PINs. |
| Date of death (final return only) | Are you filing this return for someone who has died? (Yes shows 'Date of death') | Removes an alarming box from everyone's screen. |
| Occupation * | Your job or occupation (for example: teacher, retired, student) | Examples answer the common 'what do I put?'. |
| Does your Social Security card say "Not valid for employment"? | keep (under 'less common') | Clear, but rare. |
| Are you a U.S. citizen, U.S. national or qualified alien? | Are you a U.S. citizen? (No -> 'Which describes you: U.S. national / lawful permanent resident or other qualified alien / none of these') | Most answer the first part instantly; terms explained only to those who need them. |
| Did you serve in a combat zone during 2026? | (remove from this screen) | Asked on the situations screen. |
| Middle initial | Middle initial (optional) | Optional marker per the standard. |
| Spouse's Occupation * / Spouse middle initial | Your spouse's job or occupation / Middle initial (optional) | Consistent casing and possessive. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Enter your details exactly as they appear on your Social Security card. They go at the top of your Form 1040. | shorten | Type your name exactly as it is on your Social Security card. |
| Help: Social Security Number (SSN) or ITIN - 146 words ('Type the 9 digits from your Social Security card. The dashes are added for you. An incorrect or missing SSN can increase your tax, reduce your refund or delay your refund...') | shorten | What: the 9-digit number on your Social Security card. No SSN? Use your ITIN (starts with 9). Don't have either? You need one before you can file - see 'How to get one'. Under 60 words. |
| Help: Date of death - 210 words | shorten | Only for a return filed for a person who died in 2026 or before this return is filed. Otherwise leave it out. Under 50 words; filing details for survivors on a separate help page. |
| Help: U.S. citizen, U.S. national or qualified alien - 131 words ('New for 2026 (Schedule 3-A, Federal Public Benefit). The refunded part of the earned income credit, additional child tax credit...') | shorten | Why we ask: from 2026 some refundable credits are paid only to citizens, nationals and certain lawful residents. Who is a 'qualified alien': green-card holders and a few other groups (list). Under 80 words. |
| Help: Identity Protection PIN (IP PIN) - 144 words | shorten | A 6-digit number the IRS mails each year to people who asked for one or were victims of identity theft. No letter from the IRS? Leave it out. Lost it? Get it at IRS.gov/IPPIN. |
| Help: Date of birth - 141 words ('Type the 8 digits (year, month, day; the dashes are added for you)...') | shorten | Month, day, year. We use it for age-based amounts (for example the extra standard deduction at 65). |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Combat zone question | Always on this screen; asked on the situations screen | TaxScenarioService (military cards); combat-pay form |
| IP PIN box | User has not said the IRS sent one | New Yes/No; pre-answered Yes if a PIN is already saved |
| Date of death | User has not said the return is for someone who died | New Yes/No; saved dateOfDeath |
| 'Not valid for employment' question | User is a U.S. citizen (cards issued to citizens do not carry the legend) | citizenship answer on this screen |
| Citizenship detail (national / qualified alien) | User answered 'U.S. citizen: Yes' | this screen |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Did you serve in a combat zone? | Tax scenarios ('I served in a combat zone'), Combat pay form | Situations screen -> Combat pay |
| Name and SSN | Every statement (recipient name/TIN), Filing status MFS boxes (for the spouse) | This screen; statements pre-fill the recipient from it |
| Date of death | Filing status ('Date your spouse died'), spouse Identification | The person's own details |
| Citizenship / residency status | Address ('main home in the United States'), Dependent screen (three similar questions per dependent), Filing status (nonresident spouse) | Person's details for citizenship; Address for residence |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| First name, middle initial, last name, SSN, occupation | Uploaded 2025 Form 1040 (already done by the upload) or last year's return in the app | Filled, tagged 'from your 2025 return' |
| Name and SSN | First W-2 entered or uploaded (employee name and SSN) when nothing else exists | Offered: 'Use the name on your W-2?' |
| Citizenship = Yes, 'Not valid for employment' = No | Not safe to pre-select; leave unanswered inside 'less common' and treat unanswered as not blocking | No default |

## Input speed

- Typical user: Single employee, U.S. citizen, no IP PIN
- Today: 5 typed boxes (first, last, SSN, date of birth, occupation) + reads 6 more boxes/questions that do not apply; may answer 3 Yes/No (3 clicks); date typed blind as YYYY-MM-DD (estimate)
- After: 5 typed boxes (0-1 if last year's return was uploaded: date of birth only), 0 extra reading
- Biggest saving: Moving five rare items behind one disclosure halves what a typical user must read; with the upload only the date of birth is typed.

## Quick wins

- Rename to 'About you'; show the person's name in the page frame.
- Move IP PIN, date of death, 'Not valid for employment' behind 'Other / less common situations'.
- Remove the combat-zone question from this screen.
- Show the date of birth while typing, as MM/DD/YYYY.
- Fix widths (initial, SSN, PIN, occupation) and cap the column.
- Give Yes/No groups a proper group label for screen readers.
- Delete the hidden 'Taxpayer identity' header markup.

## Bigger changes

- One 'About you' page (identity + address) per person, same component for you, spouse and dependents.
- Shared input kit (visible borders, segmented Yes/No, content-based widths).
- Duplicate-SSN and IRS name-format checks at the field.

## Questions for the owner

- Must every filer answer the citizenship question from 2026 (it gates refundable credits), or may it sit under 'less common' with No treated as the exception?
- May the date of birth be shown unmasked while typing?
- Is occupation required to work out the return, or only at filing?
- Should Identification and Address become one 'About you' screen?

## Possible defects

- Section header and Clear are present but hidden (display:none) - no clear action on this form.
- Yes/No groups have no programmatic name (label without 'for', div without role).
- Field key 'servedInCombatZone2025' is used for a 2026 question.
- Date of death accepts dates up to today for a 2026 return, but the label says 'final return only' without stating the year range (message exists only as a validation text).

## Suggestions for the standard

- Add to S15: which values are masked (SSN, PINs) and which are not (dates of birth), and that masking never applies while typing unless the user chooses.
- Add a person-details pattern: the same 'About <person>' layout for you, spouse and each dependent, with the person named in the page frame.
- Add to S6: a 'less common' group opens by itself when it already contains an answer.

## Tax wording to verify

- The 2026 citizenship question follows the wording of the new Schedule 3-A (citizen, national or qualified alien); if split into two steps the three categories must still map exactly to the form's boxes.
- ITIN holders are not eligible for some credits; 'Social Security number (or ITIN)' must not imply they are equivalent.
- 'Filing for someone who has died' covers death in 2026 or before the return is filed; keep both in help.
- Hiding 'Not valid for employment' for citizens is a simplification - verify with IRS/SSA text before applying.

## Not checked

- Error states and the save banner on this form (seen only on other forms' captures in screens/shell).
- identification-taxpayer.yaml was not compared line by line.
- Keyboard tab order was inferred from the template, not tested.
- Default values: the model starts with all three Yes/No questions unanswered (null) in code; the Yes shown in the capture is saved test data.

