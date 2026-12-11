# Address

- Tab: taxpayer | Section: Personal | Form id: `address-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-address-taxpayer.component.ts:39 (template 43-235; help data/address-help.ts; shell.component.ts:433, sidebar item :960)`
- Spouse copy: `address-spouse (form-address-spouse.component.ts)` - Starts with a checkbox 'Same as the Family Head's address' (checked on a joint return) and a read-only preview of that address; the full set of boxes appears only when unchecked. This is the one place in the batch where a fact is reused instead of re-asked - but it names the other person 'the Family Head'. The spouse has their own email and phone boxes.
- Purpose: The mailing address for your tax return, whether you lived in the United States, and (optionally) your email and phone.
- Who needs it: Everyone - common. The foreign-address boxes are for the few who live abroad (rare).
- Proposed name: **About you (second group: Your address) - or 'Your address' if kept separate** - Where the IRS should send mail about this return.
- Placement: merge with identification-taxpayer into one 'About you' page (second group) - reason: both are short personal details from the same papers; alphabetical order currently makes Address the first Personal screen, before the user's name

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Fits one window; rows are tidy. But ZIP is 318 px and State 318 px, County is 993 px wide, the two opening questions sit side by side so their answers read as one row of four radios, and the State dropdown is the only white bordered control among grey borderless ones. |
| language | 3 | Mostly plain. 'Is this a foreign address?' answered by 'US address / Foreign address' is a mismatch (a Yes/No question with non-Yes/No answers); 'Foreign province/state/county'; the title says 'Home address' in code but the note says where the IRS can reach you (mailing address). |
| sections | 2 | No visible grouping of three different things: residence test, mailing address, contact details. |
| flow | 2 | Opens with a question most people find odd, before any address is shown; the residency question that affects credits sits beside it as if part of the address. It is the first Personal screen only because of alphabetical sorting - before the user's own name. |
| speed | 3 | Four or five typed boxes plus a state pick and two radio answers. ZIP could fill city and state; last year's upload pre-fills the address. No address lookup. |
| relevance | 3 | Foreign boxes are properly hidden until chosen. County is shown to everyone though used only for one rare form (per its help text). Email/phone optional but unmarked. |
| consistency | 2 | Hidden section header (as on Identification); different control looks in one row; radios tiny; widths not by content; placeholder 'e.g.' examples that look like values in grey boxes. |

## Today

A card titled 'Address' with the note 'The address where the IRS can reach you, and optional contact details.' The first row holds two required radio questions side by side: 'Is this a foreign address? *' (US address / Foreign address) and 'Was your main home in the United States for more than half of 2026? *' (Yes / No). Then Street address or P.O. box + Apartment number (487 px each), City + State + ZIP code (318 px each), 'County (optional)' across the full 993 px, and Email address + Phone number. Each of the ten boxes has a green (i) at the far right of its column. First because the sidebar is alphabetical, this is the first screen in the Personal section. With a foreign address the city/state row is replaced by City, Foreign country, Foreign province/state/county and Foreign postal code (from code, not seen).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (hidden title: 'Home address') | always | 2 | Two radio questions; the address boxes below depend on the first. |
| US address boxes | 'US address' selected | 6 | Street, apartment, city, state, ZIP, county. |
| Foreign address boxes | 'Foreign address' selected | 6 | From code, not seen. |
| Contact | always | 2 | Email, phone - no heading; not marked optional in the label (the help title says optional). |

Counts: sections 1, questions default 10, questions all open 10, help icons 10, notes 1, words all open 60, height default px 856, height expanded px 856, first question y px 211

## Findings

- **[High / flow / effort S]** The form opens with 'Is this a foreign address? *' answered by 'US address' / 'Foreign address' - a Yes/No question with different answers - before any address box is visible when unanswered. Roughly 99 in 100 filers have a US address.
  - Evidence: screens/personal/address-taxpayer.default.png; template lines 57-73; personal.md PE-15
  - Recommendation: Show the US address boxes straight away, with a link under them: 'My address is outside the United States'. No required question for the common case. (S5, S6, S11)
- **[Medium / sections / effort S]** 'Was your main home in the United States for more than half of 2026? *' is placed in the first row as if it were part of the address. It is a residency test that affects credits (its help is 183 words about the Form 1040 checkbox and credits) and is a different fact from where mail goes.
  - Evidence: template lines 74-90; data/address-help.ts isMainHomeInUSA (183 words)
  - Recommendation: Ask it after the address under its own small heading ('Where you lived in 2026'), pre-answered Yes when the address is in the 50 states or DC, with one line saying why it is asked. (S5, S10, S11)
- **[Medium / layout / effort S]** Widths ignore content: ZIP code 318 px for 5 digits, State 318 px, City 318 px, County 993 px for a word like 'Suffolk', Apartment number 487 px, Phone 487 px. The two opening radio groups are side by side, so the eye reads 'US address  Foreign address  Yes  No' as one line.
  - Evidence: data/metrics/address-taxpayer.default.json controlWidths 487x4 | 318x3 | 993x1; screenshot
  - Recommendation: Reading column; street full column, apartment 120, city 320, state 200, ZIP 96, county 200, phone 200, email 320. One question per row. (S2, S15)
- **[Medium / relevance / effort S]** 'County (optional)' is shown to every user on its own full-width row; its help says it is used only on Form 4547 (Trump Account election).
  - Evidence: template lines 143-151; address-help.ts county (56 words)
  - Recommendation: Ask for the county on the screen that needs it (the Trump account election), or show it here only when that election is in play. (S7)
- **[Medium / speed / effort M]** City, state and ZIP are typed/picked separately in that order; nothing is derived. The state is a dropdown of codes ('NY') although the help has to explain the codes.
  - Evidence: template lines 121-141; address-help.ts state
  - Recommendation: Order ZIP first, then fill city and state from it (editable). State list shows full names with the code ('New York (NY)') and accepts typing. (S26)
- **[Low / language / effort S]** Labels: 'Street address or P.O. box *', 'Apartment number' (also used for suite/unit), 'Foreign province/state/county *', 'Foreign postal code *', 'Foreign country *' - the word 'Foreign' repeated on boxes that only appear for a foreign address; Email and Phone not marked optional although the help calls them optional.
  - Evidence: template lines 154-176, 180-193
  - Recommendation: 'Apartment, suite or unit (optional)', 'Country', 'Province, state or county', 'Postal code', 'Email (optional)', 'Phone (optional)'. (S14, S18)
- **[Medium / validation / effort S]** Two generic errors can show together at the bottom of the form on save: 'Complete the address location questions to continue.' and 'Complete the required address fields for the selected address type.' They do not name the boxes; the checklist names them differently ('Foreign address?', 'Main home in the U.S.?').
  - Evidence: template lines 196-197; utils/personal-requirements.ts:19-31
  - Recommendation: Mark each empty required box at the box, and list them once on save with links ('Street address, ZIP code'). (S23)
- **[Low / consistency / effort M]** The State dropdown is white with a 1 px border and 39 px high; the text boxes around it are grey with no border and 41 px high; date-less but the same mismatch exists on Identification. The (i) icons are green.
  - Evidence: screenshot row 'City / State / ZIP code'; metrics controlHeights 41x7 | 39x1
  - Recommendation: One kit for text, select and date (white, bordered, 40 px). (S16)
- **[Medium / prefill / effort M]** On the spouse tab the address is reused well ('Same as the Family Head's address' with a preview). The same reuse is missing elsewhere: statements and dependents ask for addresses again, and this screen does not offer the address printed on an uploaded W-2 or last year's return when empty.
  - Evidence: form-address-spouse.component.ts:62-68; component ngOnInit loads only saved data
  - Recommendation: When empty, offer 'Use the address from your 2025 return / your W-2'. Keep the spouse pattern and reword it ('Same address as <first name>'). (S8, S9)
- **[Low / other / effort S]** Email and phone here are separate from the account's sign-in email (profile menu). A user may wonder why the app asks for an email it already has, and whether the IRS will use it.
  - Evidence: template lines 180-193; address-help.ts emailAddress (74 words)
  - Recommendation: Pre-fill the email from the account, label it 'Email to print on your return (optional)', and say in one line that the IRS does not start contact by email. (S8, S21)
- **[Medium / accessibility / effort S]** Radio questions use a <label> with no 'for' and a div group without role or name (same defect as Identification); '*' is the only required signal; placeholders are used as examples in low-contrast grey inside grey boxes ('e.g. 4B').
  - Evidence: template lines 59-71
  - Recommendation: Named radio groups; examples under the box as hint text, not as placeholder. (S18, S22, S25)
- **[Low / defect / effort S]** Section title 'Home address' and the Clear button are present in the markup but hidden (display:none), as on Identification; and the hidden title says 'Home address' while the visible note and the IRS form mean the mailing address (a P.O. box is allowed).
  - Evidence: form-address-taxpayer.component.ts:53-56, 265-267
  - Recommendation: Remove the hidden header; use 'Mailing address' as the visible sub-heading. (S10, S20)

## Proposed form

1. **Mailing address** - shown when: always; pre-filled from last year's return when available ('from your 2025 return - still right?')
   - ZIP code
   - City (filled from ZIP)
   - State (filled from ZIP)
   - Street address
   - Apartment, suite or unit (optional)
   - (link) My address is outside the United States
   - _Order may stay street-first to match how addresses are written, with ZIP filling city/state when it is typed. Reading column; widths by content._
2. **Address outside the United States** - shown when: link chosen
   - Country (searchable list)
   - Street address
   - City
   - Province, state or county
   - Postal code
   - _Replaces step 1's boxes. Phone box switches to international format._
3. **Where you lived in 2026** - shown when: always; pre-answered Yes with source when the address is in the 50 states or DC
   - Did you live in the United States for more than half of 2026? Yes / No
   - _Segmented Yes/No. One muted line: 'This decides some credits.' Territory and foreign addresses: not pre-answered._
4. **Contact details (optional)** - shown when: always, visually lighter
   - Email (optional) - pre-filled from your account
   - Daytime phone (optional)
   - _Both clearly optional; do not count toward 'done'._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Address (title) | Your address | Person wording. |
| The address where the IRS can reach you, and optional contact details. | Where should the IRS send mail about this return? | One clear purpose; contact details get their own heading. |
| Is this a foreign address? *  (US address / Foreign address) | (link under the address) My address is outside the United States | No question for the common case. |
| Was your main home in the United States for more than half of 2026? * | Did you live in the United States for more than half of 2026? | Shorter; 'main home' explained in help. |
| Street address or P.O. box * | Street address (or P.O. box if mail isn't delivered to your home) | States the IRS rule that changes what to type. |
| Apartment number | Apartment, suite or unit (optional) | Covers all cases; optional marked. |
| County (optional) | (move to the screen that needs it) | Not needed by most. |
| Foreign province/state/county * | Province, state or county | 'Foreign' is implied. |
| Foreign postal code * | Postal code | Same. |
| Email address / Phone number | Email (optional) / Daytime phone (optional) | Matches Form 1040; optional marked. |
| Same as the Family Head's address (spouse) | Same address as <first name> | No 'Family Head'. |
| Complete the address location questions to continue. | Still needed: Street address, ZIP code. | Names the boxes; nothing is blocked, so no 'to continue'. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The address where the IRS can reach you, and optional contact details. | shorten | Where should the IRS send mail about this return? |
| Help: Main home in the United States (2026 residency) - 183 words ('Answer Yes if your main home was in the United States for more than half of 2026. On a joint return the box covers both spouses: check it only if...') | shorten | Why we ask: some credits are paid only to people who lived in the U.S. more than half the year. The 50 states and DC count; time away for work, school or military service still counts. On a joint return, answer Yes if either of you did. (Verify the joint-return rule against the 2026 instructions.) |
| Help: U.S. or foreign address - 109 words | shorten | U.S. address includes the 50 states, DC, U.S. territories and military (APO/FPO) addresses. Choose 'outside the United States' only for an address in another country. |
| Help: County (optional) - 56 words ('...It is used only on Form 4547 (Trump Account Election(s))...') | move to help | Moves with the box to the Trump account election screen. |
| Help: Email address (optional) - 74 words; Phone number (optional) - 73 words | shorten | Printed next to your signature on Form 1040. Optional. The IRS does not start contact by email or text. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'Is this a foreign address?' as a required question | Always - default to U.S. boxes with a link for the exception | n/a (design change); saved isForeignAddress keeps working |
| County | No Trump account election (Form 4547) on the return | The form that owns that election (income adjustments / dependent screens, per help text) |
| Foreign boxes | U.S. address (already done) | isForeignAddress on this form |
| Spouse address boxes | Joint return and 'same address' (already done) | address-spouse sameAsTaxpayerAddress |
| Residency question prompt | Never hide; pre-answer from the address state | state on this form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Address | Spouse address (handled with 'same as'), Dependent screen, statement recipient address boxes, Filing status community-property hint (reuses it - good), rental/home-office property addresses (different facts) | This screen; others show it read-only or offer 'same as your address' |
| Lived in the U.S. more than half the year | Dependent ('Did this dependent live with you in the United States for more than half of 2026?'), Earned income credit and Child Tax Credit settings (residency tests), tax scenarios 'I moved to or left the U.S. during the year' | This screen for the filer; credits read it |
| State of residence | Filing status (community property; registered domestic partner) - already read from here | This screen |
| Email / phone | Account profile (sign-in email); Third party designee asks another phone | Account for sign-in; this screen for what prints on the return (pre-filled) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Street, city, state, ZIP | Uploaded 2025 Form 1040 (already done) or last year's return in the app | Filled with 'from your 2025 return - still right?' |
| Address when nothing else exists | Employee address on the first W-2 entered | Offer button 'Use the address on your W-2' |
| City and state | ZIP code | Filled as the ZIP is completed; editable |
| Lived in the U.S. more than half the year | Address in the 50 states or DC | Pre-answered Yes with 'from your address - change if you lived abroad for more than half the year' (owner decision needed on pre-selecting) |
| Email | Account sign-in email | Pre-filled, optional, editable |

## Input speed

- Typical user: U.S. resident with a street address, last year's return not uploaded
- Today: 2 radio clicks + 4 typed boxes (street, city, ZIP, optional apartment) + 1 state pick from 56 codes; reads 10 labels (estimate)
- After: 3 typed boxes (street, ZIP, optional apartment), city/state filled, residency pre-answered: 0-1 clicks. With last year's return uploaded: 0 typed, 1 confirm
- Biggest saving: Dropping the two required opening questions for the common case and filling city/state from the ZIP.

## Quick wins

- Default to the U.S. address boxes; make 'outside the United States' a link.
- Move the residency question below the address with its own small heading.
- Fix widths (ZIP 96, state 200, county 200) and stop the full-width County row.
- Mark Email, Phone and Apartment '(optional)' in the label.
- Replace the two generic errors with a list of the empty boxes.
- Reword the spouse checkbox: 'Same address as <first name>'.
- Remove the hidden 'Home address' header markup.

## Bigger changes

- ZIP-to-city/state fill and a searchable state list with full names.
- Reuse of this address across statements and dependents ('same as your address').
- Move County to the Trump account election screen.
- Merge into 'About you'.

## Questions for the owner

- May the residency question be pre-answered Yes from a U.S. address (S17 says never pre-selected; S5 says use what the app knows)?
- Can County move to the screen that needs it?
- Should the Personal section stop sorting alphabetically so 'About you' comes before the address?
- Is an address lookup/validation service acceptable later, or ZIP-only fill for now?

## Possible defects

- Hidden section header says 'Home address' while the form collects the mailing address; the Clear button is hidden, so this form cannot be cleared.
- Two overlapping generic errors can appear together on save (template lines 196-197).
- Email and Phone help titles say '(optional)' but the labels do not.
- Radio questions have no programmatic group name.

## Suggestions for the standard

- Add an address pattern to the standard: one layout (street, apartment, city, state, ZIP; country switch as a link), ZIP fills city/state, reused everywhere an address is asked.
- Clarify S17 vs S5: when the app can infer a Yes/No from another answer, it may pre-answer if it shows the source and the answer is harmless to correct.
- Add: placeholders are not used for examples; examples go in hint text.

## Tax wording to verify

- The Form 1040 box is about the filer's (and on a joint return the spouse's) main home being in the U.S. for more than half the year; 'United States' here means the 50 states and DC - territories do not count for this box although they are 'U.S. addresses' for mailing. Wording and the pre-answer rule must keep that difference.
- A P.O. box is allowed only if the post office does not deliver to the home - keep that condition next to the box.
- Do not abbreviate the foreign country name (IRS instruction) - the list must output full names.
- 'Did you live in the United States' must stay equivalent to 'main home in the United States' (temporary absences count as time at home); verify phrasing against the 2026 Form 1040 instructions.

## Not checked

- Foreign-address state: from code, not seen (the expanded capture equals the default).
- Spouse copy viewed only via code; its screenshots were hashed (default = expanded) but not opened.
- address-taxpayer.yaml not compared line by line.
- Default values: both opening questions start unanswered (null) in code; 'US address' and 'Yes' in the capture are saved test data, so the unanswered first view (no address boxes at all) was not seen.

