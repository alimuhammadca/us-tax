# Alternative fuel vehicle refueling credit (Form 8911)

- Tab: taxpayer | Section: Deductions | Form id: `alt-fuel-credit-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-alt-fuel-credit.component.ts:59`
- Spouse copy: `alt-fuel-credit-spouse` - Same component. On a joint return the subtitle becomes 'On a joint return a charger or fueling property your spouse owns goes on the same Form 8911. Enter it here.'; gate 'Did your spouse place ...'; 'Did the original use of the property begin with your spouse?'; 'Is it installed at your spouse's main home?'. Different saved field names (spouseHasAltFuelCreditInputs, spouseProperties). Spouse screenshot (default state) not opened; from code.
- Purpose: If you installed an electric car charger (or other clean-fuel pump) at home or at your business in the first half of 2026, enter it here to get a credit of up to $1,000 for a home charger.
- Who needs it: People who had a home EV charger installed and working between January 1 and June 30, 2026, in an eligible (rural or low-income) area; a few businesses. Occasional, and the credit ends for property placed in service after June 30, 2026 (per the screen).
- Proposed name: **Home EV charger credit** - Up to $1,000 for a charger (or other clean-fuel pump) that was working by June 30, 2026, in a qualifying area (Form 8911).
- Placement: stay, renamed, and grouped with Clean vehicle credit and Electric vehicle credit under one 'Electric vehicles and chargers' entry; reason: three look-alike names today (DE-4). Consider one list for both spouses on a joint return instead of two copies.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Card inside a card; latitude and longitude split across two grid rows; three different input widths (288 / 248 / 298 px); no reading column. |
| language | 3 | Good gate and short labels, but 'Census tract GEOID', 'placed in service', 'original use', 'Section 179 deduction taken', 'Schedule K-1 code AO' and the sidebar name itself are not ordinary words. |
| sections | 2 | No grouping inside the property: identity, dates, eligibility, business use, registration and owner run together without sub-headings. |
| flow | 2 | The K-1 amount comes before any property; the three questions that can end the credit come after the user has typed address, coordinates, dates and cost. |
| speed | 2 | A homeowner types coordinates to six decimals and an 11-digit tract code that the app could look up or help find; several optional fields sit in the main path. |
| relevance | 3 | The gate is clear and business-only questions hide until business use is above 0%; but the form is shown after the credit's end date with no time rule and to people with no home or vehicle signal. |
| consistency | 2 | Shared frame, but the only form in the batch with a nested item card, placeholders used as instructions ('Optional', 'If any', 'Only for a payment or transfer election'), and 'the filer' in labels. |

## Today

The screen opens with a two-line paragraph and a card 'Claiming the credit' with a plain gate: 'Did you place an electric vehicle charger or other alternative fuel refueling property in service in 2026?'. Yes shows, in the same card, 'Credit from a partnership or S corporation (Schedule K-1 code AO)', and a second card 'Refueling property' that contains a bordered 'Property 1' card inside it. The property asks Description, Address, Latitude, Longitude, 'Name for this property', two dates and cost in a three-column grid, then four yes/no questions with orange 'no credit' warnings, a census tract GEOID ('11 digits'), a certification number, 'Business or investment use %', an IRS registration number and the owner's name and TIN. A homeowner meets about 17 questions; nothing shows the credit amount.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Claiming the credit | always | 2 | Gate plus, after Yes, a K-1 amount box that few homeowners have. |
| Refueling property | Gate Yes | 15 | A section card with a second bordered card 'Property 1' inside it (card in card); the outer card has a title and no Clear. |

Counts: sections 2, questions default 1, questions all open 17, help icons 17, notes 2, words all open 175, height default px 856, height expanded px 1518, first question y px 346

## Findings

- **[High / flow / effort M]** Questions that end the credit come late and only produce a small orange line while everything stays open: 'Was it placed in service in an eligible census tract?' -> 'Property outside an eligible census tract gets no credit.'; 'Did the original use of the property begin with you?' -> 'Used property gets no credit.'; 'Is it used mostly outside the United States?' -> 'Property used mostly outside the United States gets no credit.'; date -> 'Placed in service outside 2026 or after June 30, 2026: no credit on this return.' They follow Description, Address, Latitude, Longitude, Name, two dates and Cost.
  - Evidence: component :99-121; tiles/forms/deductions_4/alt-fuel-credit-taxpayer.expanded.1.png y 948-1215
  - Recommendation: Ask the four quick checks first (date working, new, in the United States, eligible area). On a failing answer say 'This charger does not qualify because ...' and close the rest. (S6, S11, S23)
- **[High / speed / effort M]** A homeowner is asked for 'Latitude' ('e.g. 30.267153'), 'Longitude' ('e.g. -97.743057') and 'Census tract GEOID' ('11 digits'), plus a yes/no on whether the tract is eligible. No link or lookup is on the screen; the user must already know what a GEOID is.
  - Evidence: component :93-94, :110-117; expanded.1.png y 709-830 and y 1010-1045
  - Recommendation: Ask the address once (use the home address from Identification when it is the main home) and help the user get the tract: a visible 'Find my census tract' link to the official lookup with three steps, or an in-app lookup. Ask coordinates only if the form truly requires them for a home charger (check the Form 8911 instructions). (S8, S21, S26)
- **[Medium / sections / effort S]** 'Refueling property' is a section card that holds another bordered card 'Property 1' with its own Clear and Remove. The outer card has only a title. Inside, 15-17 questions have no sub-headings.
  - Evidence: component :81-82; expanded.1.png y 601-680 (two nested borders)
  - Recommendation: One level: each property is the section card ('Charger 1 - Level 2 charger, 12 Oak St'), with plain sub-headings 'Does it qualify?', 'The charger', 'Business use', 'Less common'. (S10, S12)
- **[Medium / flow / effort S]** The first thing after the gate is 'Credit from a partnership or S corporation (Schedule K-1 code AO)' - before any property. Conversely, a person whose only credit is from a K-1 must answer Yes to 'Did you place an electric vehicle charger ... in service in 2026?', which is not true for them, and then gets an empty 'Property 1' card.
  - Evidence: component :76-79; gateQuestion :277-279; expanded.1.png y 446-500
  - Recommendation: Move the K-1 amount to 'Less common' at the end, or take it from the K-1 on file; let it be entered without claiming to own a charger. (S6, S11)
- **[Medium / layout / effort S]** The three-column grid lays fields in source order: row 1 'Description | Address | Latitude', row 2 'Longitude | Name for this property | Date construction began', row 3 'Date placed in service | Cost, with installation'. The coordinate pair and the date pair are each split across rows.
  - Evidence: expanded.1.png y 700-920
  - Recommendation: One question per line (pairs side by side only when they are a pair: latitude + longitude, the two dates), in a reading column. (S2, S11, S15)
- **[Medium / reveal / effort S]** Shown to every homeowner: 'Name for this property' (placeholder 'Optional'), 'Date construction began', 'Certification or permit number' ('If any'), 'Business or investment use %', 'IRS registration number' ('Only for a payment or transfer election'), 'Owner's name, if not the filer' ('Optional'), 'Owner's TIN, if not the filer' ('SSN or EIN').
  - Evidence: component :95-98, :115, :122, :138-143
  - Recommendation: Ask 'Is any of it used for business?' (No hides the % and everything behind it). Put registration number, owner and certification under 'Less common'. Drop the separate nickname - use the description as the card title. (S6, S18)
- **[Low / language / effort S]** Placeholders carry rules that vanish on typing: 'Optional', 'If any', '11 digits', 'Only for a payment or transfer election', 'SSN or EIN'. Labels say 'the filer' ('Owner's name, if not the filer').
  - Evidence: component :95, :114-115, :138-143
  - Recommendation: '(optional)' in the label; format hints under the box; 'you' / 'your spouse' instead of 'the filer'. (S18, S20, S21)
- **[Medium / other / effort S]** No result. The subtitle says 'up to $1,000 for one at the main home' but after entering cost the screen never says what the credit will be (30% of cost up to $1,000 for personal use, per the subtitle's own figures - percentage to be verified).
  - Evidence: altFuelSubtitle; no result element in the template
  - Recommendation: Show 'Credit for this charger: $...' under the cost once the checks pass. (S13)
- **[Medium / relevance / effort S]** The form is offered all year although 'Property placed in service after June 30, 2026 gets no credit.' A user who installs a charger in September answers Yes to the gate, types everything, and learns it from an orange line under the cost.
  - Evidence: altFuelSubtitle; date warning :109
  - Recommendation: Put the cut-off in the gate: 'Did you have a charger installed and working between January 1 and June 30, 2026?' (S5, S7)
- **[Low / validation / effort S]** 'A census tract GEOID is 11 digits.' is shown when the value is wrong - good - but as a line below the whole row, not at the field; warnings are orange 13.6 px text with no icon. 'Is it used mostly outside the United States?' is a reverse-polarity question between two normal ones (Yes is the bad answer).
  - Evidence: component :117, :120-121; expanded.1.png y 1148-1215
  - Recommendation: Errors at the field; phrase all eligibility checks so Yes means 'qualifies' ('Is it used in the United States?'). (S23)
- **[Medium / consistency / effort S]** Sidebar says 'Alternative fuel vehicle refueling credit (Form 8911)'; the subject is called 'refueling property' in the gate, section title and help; the user calls it a charger. It sits two items away from 'Clean vehicle credit (Form 8936)' and 'Electric vehicle credit (Form 8834)'.
  - Evidence: shell.component.ts:1085-1092; findings/deductions.md DE-4
  - Recommendation: Name it 'Home EV charger credit' and group the vehicle-related credits under one 'Electric vehicles and chargers' entry. (S1, S14, S20)

## Proposed form

1. **Does this apply to you?** - shown when: Always
   - Did you have an electric car charger (or other clean-fuel pump) installed and working between January 1 and June 30, 2026?
   - _No = done. No card with a Clear button around the single question._
2. **Charger 1 - does it qualify?** - shown when: Step 1 = Yes
   - Is it at the home you live in most of the year? (No -> is it used for a business?)
   - Where is it installed? (home address offered from Identification)
   - Is the address in an area that qualifies? (lookup link; then the 11-digit census tract number)
   - Was it new when you got it?
   - Is it used in the United States?
   - _Any failing answer shows 'This charger does not qualify because ...' and hides the rest of this charger._
3. **The charger** - shown when: Step 2 passed
   - What was installed?
   - Date it was ready to use
   - What you paid, including installation
   - _Result line 'Credit for this charger: $...'._
4. **Business use** - shown when: 'Used for a business' = Yes
   - What percent is business use?
   - Section 179 deduction taken for it
   - Date the installation work started
   - Prevailing wage and apprenticeship rules met? (skipped when the start date answers it)
   - _Already conditional today on business use above 0%._
5. **Less common** - shown when: Closed disclosure
   - Latitude and longitude (if required)
   - Certification or permit number
   - Does someone else own it? -> name, SSN or EIN
   - IRS registration number (pay-out or transfer only)
   - Charger credit passed to you on a Schedule K-1 (code AO)
   - _The K-1 amount can be entered without a charger._
6. **Add another charger / total** - shown when: After the first
   - _'Credit so far: $...'; sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you place an electric vehicle charger or other alternative fuel refueling property in service in 2026? | Did you have an electric car charger (or other clean-fuel pump) installed and working between January 1 and June 30, 2026? | 'Place in service' and 'refueling property' are form language; includes the cut-off. |
| Credit from a partnership or S corporation (Schedule K-1 code AO) | Charger credit passed to you on a Schedule K-1 (code AO), if any | Rare; moved to less common. |
| Description | What was installed? (for example 'Level 2 home charger') | Question with the example in the label. |
| Address | Where is it installed? | Clear which address; offer the home address. |
| Date placed in service | Date it was ready to use | Plain; 'placed in service' muted. |
| Date construction began | Date the installation work started | Matters only for business projects; hide for home. |
| Cost, with installation | What you paid, including installation | Plain. |
| Was it placed in service in an eligible census tract? | Is the address in an area that qualifies (a rural or low-income census tract)? | Says what 'eligible' means; pair with a lookup link. |
| Census tract GEOID | Census tract number (11 digits) - 'Find it' link | GEOID is unknown to the public. |
| Did the original use of the property begin with you? | Was it new when you got it (not used by someone else before)? | Plain. |
| Is it used mostly outside the United States? | Is it used in the United States? | Same polarity as the other checks. |
| Business or investment use % | Is any of it used for a business? (Yes: what percent?) | Homeowners should not see a percent box. |
| Owner's name, if not the filer / Owner's TIN, if not the filer | Does someone else own it? (Yes: owner's name; owner's SSN or EIN) | 'The filer' and 'TIN' are internal words. |
| IRS registration number | IRS registration number (only if the credit is being paid out or transferred) | Rule in the label, not the placeholder; less common. |
| Is it installed at your main home? | Is it at the home you live in most of the year? | Explains 'main home'; could be asked first. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for an electric vehicle charger or other alternative fuel refueling property you placed in service in 2026 in an eligible census tract - up to $1,000 for one at the main home. Property placed in service after June 30, 2026 gets no credit. | shorten | A credit of up to $1,000 for a home electric car charger that was working by June 30, 2026, in an area that qualifies. |
| Placed in service outside 2026 or after June 30, 2026: no credit on this return. | keep | This charger does not qualify: it must have been ready to use between January 1 and June 30, 2026. |
| Property outside an eligible census tract gets no credit. | keep | This charger does not qualify: the address is not in a qualifying area. |
| The personal-use part is allowed only at the main home. | keep | A charger for personal use qualifies only at the home you live in. |
| Construction began before January 29, 2023, so the project counts as meeting the prevailing wage and apprenticeship requirements. | keep | Work started before January 29, 2023, so the higher business credit applies - nothing more to answer. (Good pattern: the app answers from a date.) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The K-1 amount box in the main path | No partnership or S corporation Schedule K-1 on file | K-1 statement entries |
| Business use %, Section 179, start date, wage question | 'Used for a business' is No | new yes/no on this form (today: percent box always open, the rest hidden until above 0) |
| 'Is it at your main home?' | Business use is 100% (already done) | businessInvestmentUsePercentage |
| Rest of a charger's questions | A qualifying check fails | the answers on this form (warnings exist today; nothing closes) |
| Registration number, owner, certification, coordinates | 'Less common' not opened | n/a |
| Spouse copy on a joint return | Could be folded into one list with 'Who owns it?' per charger | filing-status (already read: isMfs) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Address of the main home | Identification (home address) | Identification; offered here as the default |
| Prevailing wage / construction before January 29, 2023 | Carbon oxide sequestration credit (asked there even when the date answers it) | Each form, but both should answer it from the date as this one does |
| Owner name and TIN, latitude and longitude, IRS registration number | Advanced manufacturing production credit; Carbon oxide sequestration credit | A shared block with identical labels and help |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Where is it installed? | Home address on Identification when 'at the home you live in' is Yes | Filled, with 'different address' |
| Wage and apprenticeship question | 'Date the installation work started' before January 29, 2023 (already done) | A sentence instead of a question (keep) |
| Charger credit from a K-1 | Schedule K-1 on file (only if the K-1 screen holds code AO - not checked) | 'From Schedule K-1 (<name>): $...' |
| Owner | The person whose tab this is | Not asked unless 'someone else owns it' |

## Input speed

- Typical user: A homeowner who had one Level 2 charger installed at their main home in spring 2026
- Today: Estimate: 1 gate click, about 8 typed fields (description, address, latitude, longitude, 2 dates, cost, GEOID), 4-5 yes/no clicks, a percent box to skip, 4 optional boxes to read; about 2 windows; plus time outside the app to find coordinates and the tract code.
- After: Estimate: 1 gate click, 4 quick yes/no, 4 typed fields (tract number, description, date, cost), address pre-filled; about 1 window.
- Biggest saving: Help with the census tract and dropping coordinates from the home path; qualifying checks first so non-qualifying users stop after four clicks.

## Quick wins

- Put the June 30, 2026 cut-off into the gate question.
- Reorder: qualifying yes/no questions before description, address and cost.
- Move the K-1 amount to the end.
- Replace 'the filer' with 'you' / 'your spouse'; move placeholder rules into labels.
- Remove the outer 'Refueling property' card so each property is the card.

## Bigger changes

- Census tract lookup help (link with steps, or in-app lookup from the address).
- Close a charger's remaining questions when it does not qualify, with a clear reason.
- Show the credit amount per charger and in total.
- One list for the household on a joint return.

## Questions for the owner

- Are latitude and longitude required on Form 8911 for a home charger, or only for business property? If not required, may they be removed from the home path?
- May the app link out to the official census tract lookup, or should it look the tract up from the address itself?
- After June 30, 2026 the credit ends: should the form disappear for tax year 2027?

## Possible defects

- Card-in-card: section 'Refueling property' wraps a bordered 'Property 1' card (alt-fuel-credit-taxpayer.expanded.1.png).
- A filer with only a K-1 code AO credit must answer Yes to having placed property in service and then gets an empty 'Property 1' card that Save will list as incomplete (from code; missing-answers text not read).
- No-credit warnings do not close the property; the user can keep typing into a property the app has just said gets no credit.
- 'Is it used mostly outside the United States?' has reversed polarity among Yes-is-good questions.

## Suggestions for the standard

- A rule against placeholders that carry rules ('Optional', 'If any', 'Only for ...'): rules go in the label or under the box.
- A rule that eligibility checks are phrased so Yes always means 'qualifies', and that a failed check closes what follows.
- A rule for values the user must look up on a government site: the link and the steps are on the screen, not only in help.

## Tax wording to verify

- 'Placed in service' (ready and available for use) is the legal test; 'installed and working' / 'ready to use' must keep that meaning - a charger delivered but not installed does not count.
- 'Eligible census tract' means a low-income community or non-urban tract as defined for section 30C; the plain gloss 'rural or low-income' should be checked against the Form 8911 instructions.
- 'Original use began with you' is not exactly 'new when you got it' in every case; keep the legal phrase in muted text.
- The credit percentage and the $1,000 cap are taken from the screen's own subtitle; the June 30, 2026 end date likewise - verify against the 2026 form before repeating them in new wording.

## Not checked

- Spouse copy screenshot not opened.
- Help popups (22 items) not read; not seen rendered.
- Business-use questions (Section 179, wage rules) were read from code - the capture left business use at 0%.
- Whether the K-1 statement screens hold code AO.
- The missing-answers message on Save; word count is an estimate (rendered characters / 6); keyboard behaviour not tested; intake YAML not compared line by line.

