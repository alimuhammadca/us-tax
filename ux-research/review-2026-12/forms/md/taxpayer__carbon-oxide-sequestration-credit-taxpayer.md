# Carbon oxide sequestration credit (Form 8933)

- Tab: taxpayer | Section: Deductions | Form id: `carbon-oxide-sequestration-credit-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-carbon-oxide-sequestration-credit.component.ts:86`
- Spouse copy: `carbon-oxide-sequestration-credit-spouse` - Same component with person='spouse' ('Did your spouse capture ...', sub-heading 'About your spouse'). A full second copy of a 58-question screen. Spouse screenshot (default state) not opened; wording from code.
- Purpose: For a person who owns equipment that captures carbon dioxide from an industrial plant or from the air: enter how many tons were captured and what was done with them so the credit can be worked out.
- Who needs it: Only an individual who personally owns carbon capture equipment placed in service after 2022. Very rare - close to nobody among ordinary filers.
- Proposed name: **Carbon capture credit** - For people who own carbon capture equipment and stored or used what it captured (Form 8933).
- Placement: move to a 'Business credits' group shown only when the return has a business; reason: irrelevant to ordinary filers. Do not merge with other credits - the content is unique - but share the facility block and elective-payment block with Forms 7207 and 7210.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | 2,382 px single card; two grids (2 and 3 columns) in the same card so left edges jump (57 / 379 / 541 / 702 px); no reading column; Save at the bottom only. |
| language | 1 | The hardest wording in the batch: 'qualified carbon oxide', 'tertiary injectant' (help), 'Is its placed-in-service date set by the 80/20 rule?', 'section 45Q(b)(3), 45Q(f)(6) or 45Q(f)(9) election', 'EPA e-GGRT ID number(s)', a 160-character question about prevailing wage. |
| sections | 2 | Sub-headings exist but cannot be collapsed; 'About you' holds eligibility questions that decide everything, placed four fifths of the way down. |
| flow | 2 | Eligibility ('Did you physically or contractually ensure the capture ...') and four 'cannot prepare' questions come after all the data entry. |
| speed | 2 | Three 'where it went' groups (9 boxes) always open though most facilities use one; several values are re-typed totals. |
| relevance | 1 | In every filer's Deductions list on both tabs. |
| consistency | 3 | Shared frame and controls; same template as the 7207 screen; but a three-option radio row and two grid widths inside one card, and four questions share one help popup. |

## Today

The screen opens with a three-line paragraph and a card 'The credit' with one Yes/No: 'Did you capture qualified carbon oxide in 2026 with carbon capture equipment or a direct air capture (DAC) facility?'. Yes opens a 'Facility 1' card 2,382 px tall with bold sub-headings: The facility, (The industrial facility), The carbon capture equipment, three 'where it went' groups with line numbers, About you, Other situations. It holds 14 yes/no questions, 20 number boxes and 7 text boxes, in a mix of two-column (460 px) and three-column (298 px) rows. The last line is 'Credit (Form 8933 line 9): $0'. The page is 3,049 px tall (3.8 windows).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | Card + Clear around one Yes/No. |
| Facility 1 (repeats per facility) | Gate answered Yes | 40 | One card with 6-7 sub-headings; the captured-tons boxes have no heading of their own (they follow the pipeline question under 'The carbon capture equipment'). |

Counts: sections 2, questions default 1, questions all open 41, help icons 41, notes 3, words all open 525, height default px 856, height expanded px 3049, first question y px 366

## Findings

- **[High / relevance / effort M]** 'Carbon oxide sequestration credit (Form 8933)' is listed for every filer, between 'Business interest limit' and 'Clean hydrogen production credit', on both tabs.
  - Evidence: shell.component.ts:1098-1099; tiles/forms/deductions_4/carbon-oxide-sequestration-credit-taxpayer.expanded.1.png (sidebar)
  - Recommendation: Remove from the default list; reach it from a Business credits chooser shown only when the return has a business. (S5, S7)
- **[High / flow / effort M]** Five questions decide whether the app can prepare the credit at all, and they come last: 'Did you physically or contractually ensure the capture ...' and '... its disposal, injection or utilization' (both must be Yes), and 'Are you making the section 45Q(b)(3), 45Q(f)(6) or 45Q(f)(9) election?', 'Is any of the credit from another taxpayer's election, a partnership or an S corporation?', 'Is any credit for this facility recaptured this year?' (Yes stops the return, per help 'Situations the application doesn't prepare'). Nothing on screen says so.
  - Evidence: component template (About you, Other situations); data/carbon-oxide-sequestration-credit-help.ts notSupported: 'Answering Yes stops the return'; expanded.2.png, expanded.3.png
  - Recommendation: Move these to a short pre-check directly after the gate, with the consequence written beside each question. (S6, S11, S23)
- **[High / language / effort S]** Questions use statute numbers and trade terms with no plain version: 'Is its placed-in-service date set by the 80/20 rule?', 'Are you making the section 45Q(b)(3), 45Q(f)(6) or 45Q(f)(9) election?', 'Utilized (made into a product, under section 45Q(f)(5)) (line 3)', 'EPA e-GGRT ID number(s), if available', 'Was first-year capture annualized?', 'Authority for claiming the credit'.
  - Evidence: component template lines for rule8020, specialElection, CARBON_PATHS, epaGgrtId, captureAnnualized, authorityForClaiming; expanded.1.png, expanded.2.png
  - Recommendation: Rewrite each as a plain question with the legal term in muted text after it; see label_rewrites. (S14, S20)
- **[Medium / reveal / effort S]** 'Disposed of in secure geological storage (line 1)', 'Used in an enhanced oil or natural gas recovery project, then stored (line 2)' and 'Utilized ... (line 3)' are all open with three boxes each (9 boxes).
  - Evidence: CARBON_PATHS loop in the template; expanded.2.png y 490-830
  - Recommendation: Ask 'What happened to the captured carbon oxide?' as a tick list (stored underground / used for oil or gas recovery, then stored / made into a product) and show only the ticked groups. (S6)
- **[Medium / speed / effort M]** For each path the user types 'Metric tons measured at the point of disposal' and then 'stored by you' and 'stored by another person' - three numbers where usually the second equals the first and the third is 0. The capture total is also typed separately ('Carbon dioxide captured in 2026, metric tons').
  - Evidence: CARBON_PATHS (measured / you / other); expanded.2.png
  - Recommendation: Ask 'Did anyone else store or use it for you under contract?' first; when No, fill 'by you' from the measured amount. Show 'Captured 20,000 t; accounted for 20,000 t' as a check line. (S13, S26)
- **[Medium / sections / effort S]** The captured-tons boxes ('Carbon dioxide captured in 2026, metric tons', 'Carbon monoxide captured, metric tons', 'Was first-year capture annualized?') have no sub-heading; they follow 'Investment in the transportation pipeline' under 'The carbon capture equipment'. The tax-exempt bond boxes sit under 'About you'.
  - Evidence: expanded.2.png y 270-450 and y 1125-1180
  - Recommendation: Add sub-groups 'How much was captured' and 'Financing', each with its own heading. (S10)
- **[Medium / layout / effort M]** Two grids in one card: facility and equipment rows use two 460 px columns, the 'where it went' rows use three 298 px columns, so the second column starts at 541 px in one group and 379 px in the next. Ton counts get 460 px boxes.
  - Evidence: metrics: controlWidths 460 x15, 298 x9, 420 x2, 943 x1; controlLeftEdges 57 x29, 541 x6, 379 x3, 702 x3
  - Recommendation: One grid inside a reading column; number boxes 160-200 px with 't' (metric tons) as a suffix. (S2, S15)
- **[Low / reveal / effort S]** 'What kind of facility is it?' (An industrial facility / An electricity-generating facility / A direct air capture (DAC) facility) is the first and deciding question - good - but it is three tiny radios in a row, and choosing 'electricity' opens a group headed 'The industrial facility'.
  - Evidence: component *ngIf facilityKind === 'industrial' || 'electricity' with sub-title 'The industrial facility'; expanded.1.png y 617-648
  - Recommendation: Keep it first, as a three-option choice in the standard control; head the following group 'About the plant' so it fits both kinds. (S11, S17)
- **[Medium / language / effort S]** A grey note appears after the prevailing-wage question: 'Form 7220 (Prevailing Wage and Apprenticeship (PWA) Verification and Corrections) and a statement for this facility must be attached - the application doesn't prepare them.' It is in the lightest grey on the page and easy to miss, yet it is a filing obligation.
  - Evidence: component 'form7220Note_'; expanded.2.png y 1082-1100 (section-instructions colour rgb(148,163,184), about 2.6:1 on white - calculated)
  - Recommendation: Show attachments the user must add themselves as a clear checklist at the end of the form (and in the filing step), in normal text contrast. (S21, S22)
- **[Medium / other / effort M]** Result is one line at the bottom: 'Credit (Form 8933 line 9): $0'. No rate shown, no statement of which threshold applies (1,000 / 12,500 / 18,750 tons by facility kind - in help only), so a facility below its threshold sees $0 with no reason.
  - Evidence: component 'credit_' note; help facilityKind
  - Recommendation: Result block: tons x rate per path, the x5 increase when it applies, and a plain reason when the credit is $0 ('This kind of facility must capture at least 12,500 tons a year'). (S13)
- **[Low / accessibility / effort S]** 41 help icons open 15 popups; the four 'Other situations' questions all open 'Situations the application doesn't prepare'. Help popups end with 'Source: Instructions for Form 8933 (Rev. December 2026); Form 8933 (Rev. December 2026)' while the file header says they were written from the Rev. December 2025 documents.
  - Evidence: data/carbon-oxide-sequestration-credit-help.ts header comment vs I8933 / F8933 constants
  - Recommendation: One help per group; check the revision cited. (S21)

## Proposed form

1. **Does this apply to you?** - shown when: Only when reached from the Business credits chooser
   - In 2026, did you own equipment that captured carbon dioxide from a plant or from the air and stored or used it?
   - _No = done._
2. **Can TaxBeans prepare it?** - shown when: Step 1 = Yes
   - Was the equipment first used after 2022?
   - Were you the one who captured it, or had it captured under contract?
   - Were you the one who stored or used it, or had that done under contract?
   - Any special section 45Q election?
   - Any credit passed to you by someone else, a partnership or an S corporation?
   - Any credit for this facility being taken back (recaptured) this year?
   - Are you letting another party claim part of the credit?
   - _A wrong answer shows the stop message at once. The 'after 2022' check today is only in the subtitle and help._
3. **Facility 1 - <address>** - shown when: Pre-check passed
   - What kind of facility is it? (industrial plant / power plant / direct air capture)
   - What does the plant do? (industrial only)
   - Address
   - Latitude and longitude
   - EPA reporting ID (optional)
   - Date building started
   - Date the capture equipment was first used
   - Does someone else own the facility? -> name, tax ID number
   - _Collapsible item card with summary line._
4. **About the plant** - shown when: Kind = industrial or power plant
   - Does it process gas from underground deposits? (-> well, exception, engineer's letter)
   - Emissions in 2026: carbon dioxide, carbon monoxide (tons)
   - First-year scaling? -> amount
   - Were several facilities counted together to reach the minimum?
   - _Already conditional today; keep._
5. **The capture equipment** - shown when: Always inside a facility
   - Do you own the equipment? (No -> what gives you the right to claim)
   - Capture capacity (tons a year)
   - Was equipment added on or after February 9, 2018? (-> 80/20 rule -> investment, value of old equipment, pipeline)
6. **How much was captured and where it went** - shown when: Always inside a facility
   - Tons captured in 2026: carbon dioxide, carbon monoxide
   - First-year scaling? -> amount
   - What happened to it? tick: stored underground / used for oil or gas recovery then stored / made into a product
   - Per ticked path: tons, and 'did someone else do it under contract?' -> tons by them
   - Made into a product: displacement factor; lifecycle analysis approved by the IRS?
   - _Check line 'Captured X t; accounted for Y t'._
7. **Credit amount** - shown when: After step 6
   - Did building start before January 29, 2023, or were the wage and apprenticeship rules met?
   - Was any of it paid for with tax-exempt bonds? -> two amounts
   - Do you want the unused part paid to you as a refund? -> IRS registration number
   - _Result block per path with rate; reason shown when $0; list of papers the user must attach._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you capture qualified carbon oxide in 2026 with carbon capture equipment or a direct air capture (DAC) facility? | In 2026, did you own equipment that captured carbon dioxide from a plant or from the air and stored or used it? | Lets everyone else answer No without help. |
| Is its placed-in-service date set by the 80/20 rule? | Was old equipment rebuilt so that the new parts are at least 80% of its total value (the 80/20 rule)? | Says what the rule is. |
| Are you making the section 45Q(b)(3), 45Q(f)(6) or 45Q(f)(9) election? | Are you choosing one of the special elections under section 45Q (older $10 / $20 rates, or the others in help)? TaxBeans cannot prepare the credit if Yes. | Statute list only; consequence hidden. |
| Did you physically or contractually ensure the capture of the qualified carbon oxide during 2026? | Were you the one who captured it, or who had it captured under a contract? (Needed to claim the credit.) | Shorter; states why asked. |
| Does the facility meet the prevailing wage and apprenticeship requirements, or did its construction begin before January 29, 2023 (the increased credit amount)? | Did building start before January 29, 2023, or were the wage and apprenticeship rules met? (Yes multiplies the credit by 5.) | 160 characters; the pay-off of Yes is hidden in brackets. |
| EPA e-GGRT ID number(s), if available | EPA greenhouse gas reporting ID (e-GGRT), if you have one (optional) | Expands the abbreviation; marks optional the standard way. |
| Authority for claiming the credit | You do not own the equipment - what gives you the right to claim the credit? | A bare noun phrase with no hint of what to write. |
| Metric tons measured at the point of disposal | Tons stored underground in 2026 (measured where it was put in) | Plain; unit as suffix. |
| Utilized (made into a product, under section 45Q(f)(5)) (line 3) | Made into a product | Heading with a statute and a line number. |
| Displacement factor approved by the Department of Energy | Displacement factor from your Department of Energy approval letter (between 0 and 1) | Says where to find it. |
| Was first-year capture annualized? | Is this the equipment's first year, and did you scale the amount up to a full year to meet the minimum? | 'Annualized' is jargon. |
| Tax-exempt bond proceeds used to finance it (if any) | Was any of it paid for with tax-exempt bonds? (Yes shows: Bond money used; Total added to the facility's cost) | Two always-open boxes for a rare case. |
| Credit (Form 8933 line 9): $0 | Credit for this facility: $0 | Drop the line number. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for each metric ton of carbon dioxide or carbon monoxide captured in 2026 with carbon capture equipment you placed in service after 2022, and stored, used for oil or gas recovery, or made into a product. You can choose to have the credit paid out ... | shorten | For people who own equipment that captures carbon dioxide and stores or uses it. Only equipment first used after 2022 is handled here. Most people can skip this. |
| Form 7220 (Prevailing Wage and Apprenticeship (PWA) Verification and Corrections) and a statement for this facility must be attached - the application doesn't prepare them. | keep | You must add two papers to your return yourself: Form 7220 and a statement for this facility. TaxBeans does not prepare them. (Shown in normal text colour and repeated in the end-of-form checklist.) |
| Help 'Situations the application doesn't prepare': These parts of Form 8933 aren't supported. Answering Yes stops the return until the credit is prepared another way ... | move to help | Keep the list in help; put one line on screen at the pre-check: 'If any answer is Yes, TaxBeans cannot prepare this credit.' |
| Help 'Industrial facility questions' (lines 12-15, about 140 words) | shorten | Split into one short help per question (gas from underground; emissions; first-year scaling; several facilities counted together), each under 80 words with an example. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen (both tabs) | No business on the return | business-income / farm-income forms; K-1 statement entries |
| 'About the plant' group | Kind = direct air capture (already done today) | facilityKind on this form |
| Each 'where it went' group | Path not ticked | new tick list on this form |
| Displacement factor, lifecycle analysis question | Nothing made into a product (already done today via utilizes(f)) | utilization amounts on this form |
| Owner name / TIN, bond boxes | Their yes/no is No | new yes/no on this form (today always open) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Elective payment and IRS registration number | Advanced manufacturing production credit; Clean hydrogen production credit | Per facility on each credit, one shared wording and help |
| Prevailing wage and apprenticeship / construction began before January 29, 2023 | Alternative fuel vehicle refueling credit (there the date answers it automatically: 'Construction began before January 29, 2023, so the project counts as meeting ...') | Here too: answer it from 'Date construction began' when that date is before January 29, 2023, and ask only otherwise |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Prevailing wage question | 'Date construction began' on this same card | 'Building started before January 29, 2023, so the higher credit applies' - no question (the alt-fuel screen already does this) |
| Tons stored / injected / used 'by you' | The measured amount of the same path when nobody else did it under contract | Filled, editable |
| Owner | Identification | 'Owned by you' as text |

## Input speed

- Typical user: An individual owner of one direct air capture or industrial capture unit using one disposal path (very rare)
- Today: Estimate: about 14 yes/no clicks, 12-16 typed fields, 3.8 windows of scrolling; unsupported cases found only at the end or at compute.
- After: Estimate: 7 pre-check clicks, 1 path tick, 8-10 typed fields, about 2 windows.
- Biggest saving: Hiding the screen from everyone else; for the real user, the pre-check and the path tick list.

## Quick wins

- Write the consequence beside the five deciding questions.
- Add headings for 'How much was captured' and 'Financing'.
- Rename the group shown for a power plant ('The industrial facility').
- Answer the wage question from the construction date when it is before January 29, 2023.
- Show the Form 7220 note in normal text colour.

## Bigger changes

- Remove from the default sidebar; Business credits chooser.
- Pre-check step before any data entry.
- Path tick list and 'someone else did it' reveal.
- Result block with rate, threshold and reason for $0; attachment checklist.

## Questions for the owner

- Is this credit worth keeping visible in a consumer product, or should it be reachable only by search / a business chooser?
- How should attachments the app does not prepare (Form 7220, statements, engineer's letter) be collected at filing time?

## Possible defects

- Sub-heading 'The industrial facility' is shown for an electricity-generating facility too (template condition industrial || electricity).
- Help source lines cite 'Rev. December 2026' documents while the file header says the texts were written from Rev. December 2025 (data/carbon-oxide-sequestration-credit-help.ts).
- The wage / construction-date question is asked even when 'Date construction began' already answers it (compare the alt-fuel screen's beforePwa()).
- The subtitle limits the screen to equipment placed in service after 2022, but no question or on-screen message enforces it next to the date field (from code; compute-side check not read).

## Suggestions for the standard

- A rule for 'eligibility pre-check' forms: questions whose answer ends the form come first and say so.
- A rule for must-attach papers the app does not prepare: one checklist pattern at the end of the form, normal contrast.
- Unit suffix rule for quantities (tons).

## Tax wording to verify

- 'Qualified carbon oxide', 'secure geological storage', 'tertiary injectant' and 'utilization' are defined terms in section 45Q; plain rewrites must keep the legal term in muted text.
- My plain version of the 80/20 rule ('new parts at least 80% of total value') follows the app's own help text; check against the instructions.
- 'Physically or contractually ensure' must not be weakened to 'did'; keep 'or had it done under a contract'.

## Not checked

- The captured expanded state did not choose a facility kind, so the 'industrial facility' group (about 9 more questions) was read from code, not seen.
- Spouse copy screenshot not opened.
- Help popups read from source, not seen rendered.
- Word count is an estimate (rendered characters / 6).
- Keyboard behaviour not tested; intake YAML not compared line by line.

