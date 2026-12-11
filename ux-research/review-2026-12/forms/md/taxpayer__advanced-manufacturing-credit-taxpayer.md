# Advanced manufacturing production credit (Form 7207)

- Tab: taxpayer | Section: Deductions | Form id: `advanced-manufacturing-credit-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-advanced-manufacturing-credit.component.ts:67`
- Spouse copy: `advanced-manufacturing-credit-spouse` - Same component with person='spouse': title '(spouse)', gate 'Did your spouse produce ...', 'Owner's name, if not your spouse', 'paid to your spouse'. A full second copy of a 51-question screen on the spouse tab. Spouse screenshot (default state) not opened; wording from code.
- Purpose: For a person who owns a factory that makes solar, wind, inverter or battery parts or processes critical minerals in the United States: enter what each factory sold in 2026 so the production credit can be worked out.
- Who needs it: Only someone who personally (as a sole proprietor) runs a manufacturing facility that makes these parts. Very rare for an individual return; almost every filer should never see this screen.
- Proposed name: **Factory production credit (solar, wind, battery parts)** - For people who make solar, wind, inverter or battery parts, or process critical minerals, in a US factory they own (Form 7207).
- Placement: move to a 'Business credits' group (shown only when the return has a business) - merge the entry point with Form 8933, Form 7210 and the other business credits; reason: irrelevant to ordinary filers and today sits second in everyone's list.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One 2,493 px card; fields 460 px wide for 3-6 digit numbers; no reading column (content 993 px wide); Save only at the bottom of 3.9 windows. |
| language | 2 | Gate is readable for a manufacturer, but labels carry line numbers, units and rates in brackets, and two questions are bare statute references ('section 45X(a)(3)(B) election', 'section 48C credit'). |
| sections | 2 | Seven sub-groups inside one card with no way to collapse; 'Other situations' mixes two blockers with the pay-out election, which is not rare. |
| flow | 2 | Two questions that stop the return (lines 5 and 6) are asked after address and coordinates; the third blocker is at the very end, after all the typing. |
| speed | 2 | A maker of one product scrolls past about 22 boxes that do not concern them; coordinates to six decimals are typed by hand. |
| relevance | 1 | Listed in every filer's Deductions menu and copied to the spouse tab; nothing in the app checks for a business first. |
| consistency | 3 | Uses the shared frame, radios and Clear/Remove; but list rows differ (minerals: Remove in the label row; vessels: 'Remove vessel' beside radios) and are removed without confirmation, and the grid is two columns where siblings use three. |

## Today

The screen opens with a three-line grey paragraph and one card 'The credit' holding a single Yes/No ('Did you produce eligible components in the United States and sell them to unrelated persons in 2026?'). Yes opens one very tall 'Facility 1' card (2,493 px) with seven bold sub-headings: the facility (address, date, latitude, longitude, owner, two legal yes/no questions), then 24 unit boxes labelled with form line, unit and rate ('1a. Thin film photovoltaic cell or crystalline photovoltaic cell (Capacity in direct current watts, $0.04)'), two cost boxes, a minerals list, a vessels list, 'Other situations' and a result line 'Credit (Form 7207 line 8a): $0'. Every unit box is shown at once in two 460 px columns whatever the factory makes. The page is 3,160 px tall (3.9 windows) with Reset and Save only at the very bottom.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always | 1 | A card with a title and a Clear button around one Yes/No. |
| Facility 1 (repeats per facility) | Gate answered Yes | 41 | One card, 2,493 px tall, seven sub-headings as bold paragraphs; all 24 component lines always visible. |

Counts: sections 2, questions default 1, questions all open 42, help icons 40, notes 2, words all open 510, height default px 856, height expanded px 3160, first question y px 366

## Findings

- **[High / relevance / effort M]** 'Advanced manufacturing production credit (Form 7207)' is the second item in every filer's Deductions list, on both the Family Head and spouse tabs.
  - Evidence: shell.component.ts:1101-1102; screens/deductions/advanced-manufacturing-credit-taxpayer.default.png (sidebar)
  - Recommendation: Remove it from the default list. Reach it only from a 'Business credits' chooser that appears when the return has business income (Business income, Farm income or a Schedule K-1 on file). (S5, S7)
- **[High / flow / effort M]** Three questions make the app refuse the credit when answered Yes ('Has the section 45X(a)(3)(B) election ... been made', 'Do the components include property produced at a facility for which a section 48C credit is claimed?', 'Is any of the credit from a partnership, S corporation, estate or trust ...'). They sit in the middle and at the end, look like ordinary questions, and nothing on screen says that Yes stops the return - only the help popup does ('answering Yes stops the return').
  - Evidence: component :129-130, :192; data/advanced-manufacturing-credit-help.ts (elections, otherSource); tiles/forms/deductions_4/advanced-manufacturing-credit-taxpayer.expanded.1.png and .3.png
  - Recommendation: Ask the three 'can we prepare this here?' questions first, as one short check, and show at once 'TaxBeans cannot prepare this credit when ... - what to do instead'. Do not let the user type 40 boxes before finding out. (S6, S11, S23)
- **[High / reveal / effort M]** All 24 component boxes (solar 7, wind 5, inverters 6, batteries 3, plus costs, minerals, vessels) are open for every facility. A battery plant sees 'Torque tube (for solar tracking device)' and 'Offshore wind foundation which uses a floating platform'.
  - Evidence: component :132-139; expanded.1.png and expanded.2.png; metrics: 27 number boxes, section height 2,493 px
  - Recommendation: Ask 'What does this facility make?' as a tick list (solar parts, wind parts, inverters, battery parts, electrode active materials, critical minerals, metallurgical coal, offshore wind vessels) and show only the ticked groups. (S6, S7)
- **[Medium / language / effort S]** Labels are form lines: '1a. Thin film photovoltaic cell or crystalline photovoltaic cell (Capacity in direct current watts, $0.04)' (106 characters, wraps to two lines), '3a. Central inverter (Alternating current watts, $0.0025)'. Sub-headings read 'Solar energy components - units sold (line 1)', 'Applicable critical minerals (Part IV)', 'Related offshore wind vessels sold (Part III)'. The select placeholder is 'Select the Part IV line'.
  - Evidence: component :133, :136, :146, :154, :167; expanded.1.png
  - Recommendation: Label = the product in plain words; put the unit as a suffix inside or beside the box ('watts', 'kg', 'sq m', 'kWh'), and the rate and line number in muted text under it. Sub-headings without line or Part numbers. Placeholder 'Choose the mineral'. (S14, S20)
- **[Medium / layout / effort M]** Number boxes for unit counts are 460 px wide; the address box is 943 px; the date box 460 px. Boxes are grey-filled with no visible border while the one select has a white fill and a border.
  - Evidence: metrics advanced-manufacturing-credit-taxpayer.expanded.json: controlWidths 460 x34, 420 x1, 943 x1; expanded.2.png (select vs inputs)
  - Recommendation: Use the standard widths (number 160-200 px with the unit beside it, date 160, address full reading column) and one box style for text, number, select and date. (S2, S15, S16)
- **[Medium / sections / effort S]** 'Other situations' holds one blocker question and the elective payment question. Elective payment ('Elect to have this facility's credit paid to you (elective payment)?') is the main reason an individual would use this form, and it is the last thing on the page under a heading that suggests rare cases.
  - Evidence: component :191-197; expanded.3.png
  - Recommendation: Give the pay-out choice its own group 'How do you want the credit?' with plain wording, next to the result line; keep only true rarities under 'Less common situations'. (S6, S10, S11)
- **[Medium / other / effort M]** The result 'Credit (Form 7207 line 8a): $0' is one line in black 16 px text at the bottom of each facility; there is no total across facilities and it is not visible while typing 2,000 px above it.
  - Evidence: component :198; metrics note 'auto-answer-note' 30 chars; expanded.3.png
  - Recommendation: Show a running result per product group ('Solar parts: $1,200') and a sticky total 'Credit so far: $...' for all facilities. (S13, S4)
- **[Medium / consistency / effort S]** Removing a mineral or a vessel deletes the row at once (no confirmation), while removing a facility asks. The buttons are 'Remove' (mineral, placed in the label row of 'Costs incurred') and 'Remove vessel' (placed on the New / Retrofitted radio line).
  - Evidence: component :159, :185 (inline splice) vs :380-384 (confirmDataLoss); expanded.2.png, expanded.3.png
  - Recommendation: One repeated-row pattern: titled row ('Mineral 1 - Lithium'), Remove in the same place with a confirmation or undo. (S12, S24)
- **[Medium / validation / effort S]** 'New / Retrofitted' for a vessel has no question label at all - two bare radios under the price. The vessel fields break across two rows (three text boxes and price, then radios).
  - Evidence: component :175-186; expanded.3.png top
  - Recommendation: Add the label 'Is the vessel new or retrofitted?' and bind it to the radio group. (S14, S17)
- **[Low / speed / effort M]** 'Latitude' and 'Longitude' must be typed to six decimals ('e.g. 41.652805'); the help explains the minus sign but gives no way to look the numbers up. 'Date ... placed in service' shows the placeholder 'YYYY-MM-DD'.
  - Evidence: component :110-111; expanded.1.png
  - Recommendation: Offer 'Find from the address' (or at least a one-line 'how to find this' with the sign rule under the boxes) and use MM/DD/YYYY. (S15, S21, S26)
- **[Low / language / effort S]** The opening paragraph is 365 characters and ends 'Enter each facility separately - each gets its own Form 7207.' The page title repeats the sidebar name plus '(E2E)' (the person's name in brackets).
  - Evidence: data/advanced-manufacturing-credit-help.ts advMfgSubtitle; default.png
  - Recommendation: One sentence of purpose: 'For people who make solar, wind or battery parts in a US factory they own.' Move the rest to help. (S1, S21)
- **[Low / accessibility / effort S]** Each field has its own help icon but 40 icons open only 10 distinct popups (every unit box opens the same 'Units sold' text; five facility fields open the same 'Facility information'). Help icons are <i role='button' tabindex='0'> with a click handler only - Enter/Space is not wired (from code, not tested).
  - Evidence: component :104, :211, :230 (click only); help file has 10 keys
  - Recommendation: One help link per group; make help a real button. (S21, S25)
- **[Low / defect / effort S]** Help 'Elective payment' quotes 'your election generally applies for 2025 and the 4 succeeding years' on a 2026 return, and the sources line mixes 'Instructions for Form 7207 (Rev. December 2026)' with 'Form 7207 (Rev. December 2025)'.
  - Evidence: data/advanced-manufacturing-credit-help.ts (I7207, F7207 constants; electPayment text)
  - Recommendation: Check the year in the quote and the revision named against the edition actually used.

## Proposed form

1. **Does this apply to you?** - shown when: Only when reached from the Business credits chooser
   - In 2026, did a factory you own in the United States make and sell solar, wind, inverter or battery parts, or process critical minerals?
   - _No = done, one line 'Nothing to enter'. No card, no Clear button around the single question._
2. **Can TaxBeans prepare it?** - shown when: Step 1 = Yes
   - Did you count sales to a related person or company (the related-person election)?
   - Was any of it made at a facility that also got the section 48C credit?
   - Does any of the credit come from a partnership, S corporation, estate or trust (Schedule K-1)?
   - _Any Yes shows the stop message immediately with what to do; the rest of the form stays closed._
3. **Facility 1 - <address>** - shown when: Step 2 all No
   - Address of the facility
   - Date it started operating (placed in service)
   - Location: latitude and longitude (with 'find from address' or a short how-to)
   - Does someone else own the facility? -> owner's name, owner's tax ID number
   - _Titled item card, collapsed to a summary line when not being edited ('Facility 1 - 9 Foundry Ln, Toledo OH - credit $12,400')._
4. **What this facility makes** - shown when: Inside each facility
   - Tick what it made and sold in 2026: solar parts / wind parts / inverters / battery parts / electrode active materials / critical minerals / metallurgical coal / offshore wind vessels
   - _Each tick opens only that group: amount sold per product with its unit beside the box and a group subtotal._
5. **Critical minerals / Vessels (rows)** - shown when: Their tick in step 4
   - Mineral (choose) and costs of producing it
   - Vessel name, purpose, official number, new or retrofitted, sale price
   - _Standard repeated-row pattern, Remove with confirmation._
6. **How do you want the credit?** - shown when: Facility credit above $0
   - Do you want the unused part paid to you as a refund? -> registration number from the IRS
   - _Shows 'Credit for this facility: $...' and what will be paid out or carried to next year._
7. **Add another facility / total** - shown when: After the first facility
   - _Sticky footer shows 'Credit so far: $...' with Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you produce eligible components in the United States and sell them to unrelated persons in 2026? | In 2026, did a factory you own in the United States make and sell solar, wind, inverter or battery parts, or process critical minerals? | 'Eligible components' and 'unrelated persons' need the help popup; naming the products lets almost everyone answer No at once. |
| Has the section 45X(a)(3)(B) election (sales to a related person) been made for 2026? | Did you sell any of these parts to a related person or company and choose to count those sales for the credit? (TaxBeans cannot prepare the credit in that case.) | Statute reference only; and the consequence of Yes is hidden. |
| Do the components include property produced at a facility for which a section 48C credit is claimed? | Was any of it made at a facility that also got the advanced energy project credit (section 48C)? (If yes, this credit is not allowed.) | Says what 48C is and what Yes means. |
| 1a. Thin film photovoltaic cell or crystalline photovoltaic cell (Capacity in direct current watts, $0.04) | Solar cells sold (thin film or crystalline) - unit 'watts DC' beside the box; muted: '$0.04 per watt, line 1a' | Two-line label; unit belongs with the box. |
| Applicable critical minerals (Part IV) | Critical minerals you processed | No Part numbers in headings. |
| Select the Part IV line | Choose the mineral | The user is choosing a mineral, not a line. |
| Related offshore wind vessels sold (Part III) | Offshore wind vessels you built and sold | Plain words. |
| Official number of vessel | Vessel's official number (US Coast Guard or IMO number) | Says which number (wording to be checked against the instructions). |
| Owner's name, if not you / Owner's TIN | Does someone else own the facility? (Yes shows: Owner's name; Owner's tax ID number (SSN or EIN)) | Two always-open boxes for a case that is usually No; 'TIN' is jargon. |
| Elect to have this facility's credit paid to you (elective payment)? | Do you want any part of this credit that your tax does not use to be paid to you as a refund? | Not a question today; 'elective payment' is a term of art. |
| IRS registration number for 2026 | Registration number the IRS gave you for this facility for 2026 | Says where it comes from; help should link IRS.gov/Register. |
| Is any of the credit from a partnership, S corporation, estate or trust, or allocated to beneficiaries? | Does any of this credit come to you from a partnership, S corporation, estate or trust (a Schedule K-1)? (TaxBeans cannot prepare that part.) | Names the paper; states the consequence. |
| Credit (Form 7207 line 8a): $0 | Credit for this facility: $0 | Line number is noise for the user. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for eligible components - solar and wind parts, inverters, battery cells and modules, electrode active materials and critical minerals - that you produced in the United States and sold to unrelated persons in 2026. You can choose to have the credit paid out ... | shorten | For people who make solar, wind, inverter or battery parts, or process critical minerals, in a US factory they own. Most people can skip this. |
| Help 'Lines 5 and 6': Line 5: the section 45X(a)(3)(B) election treats sales to a related person as sales to an unrelated person ... The application doesn't support it - answering Yes stops the return. | move to help | Keep the detail in help, but put the consequence on the screen next to the question: 'TaxBeans cannot prepare this credit if you answer Yes.' |
| Help 'Units sold': Part II column (d): the units of each component produced and sold in 2026, in the unit column (b) gives ... | shorten | Enter how much of each product you sold in 2026 in the unit shown beside the box. We multiply by the credit rate. For wind parts, use the rated watts of the finished turbine the part is made for. |
| Help 'Facility information' ... The instructions also ask for 'a detailed technical description of the facility' - attach it; the application doesn't prepare it. | keep | Also show on screen, at the end: 'You must add a technical description of the facility to your return yourself.' (see the missing-attachment finding in filing_flow_and_missing.md) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen (sidebar item, both tabs) | The person has no business: no Business income (Schedule C), no Farm income, no Schedule K-1 on file | business-income-taxpayer / farm-income personal forms and K-1 statement entries (StatementDataService.listEntries) |
| Spouse copy | No spouse on the return, or the spouse has no business of their own | filing-status form; business-income-spouse |
| Component groups (solar, wind, inverters, batteries, costs, minerals, vessels) | Not ticked in 'What this facility makes' | new answer on this form |
| Owner's name and tax ID number | 'Does someone else own the facility?' is No | new answer on this form (today both boxes are always open) |
| Registration number | Pay-out not chosen (already hidden today) | electPayment on this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Elective payment and IRS registration number | Carbon oxide sequestration credit (Form 8933), Clean hydrogen production credit (Form 7210) - same wording and help | Each credit keeps its own answer per facility, but one shared wording and one shared help text |
| Facility address, latitude, longitude, owner name and TIN | Carbon oxide sequestration credit; Alternative fuel vehicle refueling credit (property address, coordinates, owner) | One shared 'facility / property' block component so the three look and behave the same |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Owner (when the filer owns it) | Identification (name) | Not asked; 'Owned by you' shown as text with 'someone else owns it' link |
| Facility address | Business address on Business income (Schedule C), when one business exists | Offered as a suggestion 'Use the business address: ...' (estimate of usefulness: partial - a factory address often differs) |

## Input speed

- Typical user: A sole proprietor with one factory making one or two product types (very rare)
- Today: Estimate: 1 gate click, about 12 typed fields and 5 yes/no clicks, scrolling through 3.9 windows and past about 22 empty boxes; blockers discovered only by opening help or computing the return.
- After: Estimate: 1 gate click, 3 quick checks, 1-2 ticks, the same 8-10 typed fields, about 1.5 windows.
- Biggest saving: Not showing the screen at all to the people who are not manufacturers; for the real user, the product tick list and the early 'cannot prepare' check.

## Quick wins

- Put 'TaxBeans cannot prepare this if Yes' on the three blocker questions.
- Drop line numbers and Part numbers from sub-headings and the mineral placeholder.
- Add a label to the New / Retrofitted radios.
- Confirm before removing a mineral or vessel row; use 'Remove' for both.
- Rename the result line to 'Credit for this facility'.

## Bigger changes

- Take the screen out of the default sidebar; reach it from a Business credits chooser.
- Product tick list that reveals only the relevant unit boxes, with unit suffixes and group subtotals.
- Move the three blocker questions to the top as a pre-check.
- Collapsible facility cards with a summary line; sticky total.

## Questions for the owner

- Should credits that only a manufacturer can use be in the product at all for the first release, or hidden behind 'I have a business' until asked for?
- When a blocker is answered Yes, what should the user be told to do - file elsewhere, or continue without the credit?

## Possible defects

- Help quote says the elective payment election 'applies for 2025 and the 4 succeeding years' on the 2026 screen; source line cites Rev. December 2026 instructions and Rev. December 2025 form (data/advanced-manufacturing-credit-help.ts).
- Mineral and vessel rows are deleted without confirmation (component :159, :185).
- Vessel 'New / Retrofitted' radio group has no label (component :176).
- Help icons respond to click only; keyboard activation not wired (from code, not tested).

## Suggestions for the standard

- Add a rule for quantity fields: the unit is shown as a suffix beside the box, never inside the label.
- Add a rule for 'not supported' answers: the question says on screen that the app cannot prepare the case, and such questions come before any data entry.
- Add a rule for business-only forms: never in the default list; reached from one chooser.

## Tax wording to verify

- 'Unrelated persons' and the related-person election have defined meanings in section 45X; any plain rewrite must keep 'sold to someone not related to you' exact.
- 'Placed in service' is the legal date; 'started operating' is a gloss and should keep the term in brackets.
- The description of an official vessel number (Coast Guard / IMO) is my assumption - check the Form 7207 instructions before using it.

## Not checked

- Spouse copy screenshot not opened (wording from code).
- Help popups read from the source file, not seen rendered.
- Word count is an estimate (rendered characters / 6).
- The 42 questions counted are the captured state with one mineral and one vessel row; the possible maximum from code is about 51.
- Keyboard and focus behaviour not tested (no browser).
- Intake YAML (yamls/7207-advanced-manufacturing-credit-taxpayer.yaml) not compared line by line.

