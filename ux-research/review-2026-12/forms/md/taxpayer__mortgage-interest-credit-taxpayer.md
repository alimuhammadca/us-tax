# Mortgage interest credit (Form 8396)

- Tab: taxpayer | Section: Deductions | Form id: `mortgage-interest-credit-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-mortgage-interest-credit.component.ts:54`
- Spouse copy: `mortgage-interest-credit-spouse` - On a joint return the spouse copy is a different one-question screen: section 'Interest your spouse paid', question 'Did your spouse pay interest on the certified mortgage that isn't in the Family Head's amount?' and one amount ('Interest your spouse paid on the certified mortgage, not in the Family Head's amount'). On separate returns it is the full form with the gate 'Does your spouse claim a mortgage interest credit (a certificate in their name, or a credit carried forward) on their separate return?'. 'Family Head' appears three times in user text on the joint copy.
- Purpose: If a state or local housing agency gave you a mortgage credit certificate when you bought your home, part of your mortgage interest becomes a tax credit each year.
- Who needs it: Rare: homeowners (usually first-time buyers with modest income) who received a mortgage credit certificate (MCC) at purchase. Most homeowners have never heard of it, and the name 'Mortgage interest credit' will attract everyone who pays mortgage interest.
- Proposed name: **Mortgage credit certificate (MCC) credit** - Only for homeowners who received a mortgage credit certificate from a state or local housing agency when they bought their home.
- Placement: stay in Deductions, grouped with home items (Standard or itemized deductions' mortgage interest, Home energy credits, District of Columbia homebuyer credit) under a 'Your home' heading; list only when mortgage interest or a carryforward exists. Remove the joint-return spouse copy.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short opening, question in the first window; small radios, full-width card, borderless boxes; the eligible state (from code) is a 3-column grid like its siblings. |
| language | 2 | The purpose line is good; the questions are long and formal ('... issued by a state or local government unit or agency under a qualified mortgage credit certificate program?', '... paid to a related person?'); carryforward labels are line references to last year's form; 'Family Head' on the spouse copy. |
| sections | 3 | Sensible groups; a section title with '(line 1)' and one with '(lines 4-6)'; a rare section always open. |
| flow | 4 | Best in the batch: eligibility first, knock-outs hide the rest, then certificate, interest, carryforward. |
| speed | 3 | A real claimant types about 6 values, one of which (interest) the app can already supply; three eligibility clicks could be one. |
| relevance | 3 | Clear gate with an honest 'most people have none'; still listed for all filers including renters, and the name invites every mortgage payer. |
| consistency | 3 | Shared look and knock-out pattern; help icon in a section header; sub-fields without help; own 'row-card'. |

## Today

The page opens with a two-line purpose paragraph that helpfully says 'Most people have none - you would have received the certificate when you bought the home', and one boxed yes/no at y=346. Yes reveals three eligibility yes/no in the same card; a disqualifying answer shows an amber line ('No mortgage interest credit is allowed: the interest was paid to a related person. Schedule A home mortgage interest is not reduced.') and hides the rest - the captured 'all Yes' state ends there at 856 px. When eligible (from code, not seen), four more sections follow: 'The certificate' (issuer, number, date, address, rate, a reissue yes/no with three more fields), 'Interest paid in 2026 (line 1)' (five amounts), 'Other mortgage credit certificates in 2026' (an Add button under a 60-word note) and 'Credit carried forward from earlier years (lines 4-6)' (three amounts labelled by line numbers of last year's form).

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| The credit | always; three eligibility questions after gate = Yes | 4 | Seen. Good knock-out behaviour: later sections disappear when not eligible. |
| The certificate | gate = Yes and eligible | 9 | From code, not seen. 5 fields + reissue yes/no + 3 conditional. |
| Interest paid in 2026 (line 1) | same | 5 | From code. Interest falls back to the deductions screen when blank (good); two rare boxes ('if figured yourself', share with another owner) always open. |
| Other mortgage credit certificates in 2026 | same; cards via 'Add a certificate' | 5 | From code. Very rare; always shown with a long note. |
| Credit carried forward from earlier years (lines 4-6) | same | 3 | From code. Auto-filled when last year was done here and the boxes are blank. |

Counts: sections 5, questions default 1, questions all open 26, help icons 22, notes 4, words all open 320, height default px 856, height expanded px 856, first question y px 346

## Findings

- **[High / language / effort S]** The name 'Mortgage interest credit (Form 8396)' sounds like the place for anyone who pays mortgage interest. The real condition - holding a mortgage credit certificate - is only in the purpose text and the question.
  - Evidence: mortgage-interest-credit-taxpayer.default.png; shell.component.ts:1115
  - Recommendation: Rename to 'Mortgage credit certificate (MCC) credit' and open with 'Only for homeowners who received a mortgage credit certificate from a state or local housing agency when they bought their home.' (S1, S14)
- **[Medium / relevance / effort S]** Listed for every filer, including people with no mortgage. The app knows whether mortgage interest (Form 1098 or the deductions screen) exists.
  - Evidence: shell.component.ts:1115-1116; the component reads standard-deductions interest (component :143-147)
  - Recommendation: Show only when the person has home mortgage interest on file or last year's return carried this credit; otherwise leave out or list under 'less common'. (S7)
- **[Medium / flow / effort S]** After the gate, three more yes/no appear at once: 'Was the certificate issued by a state or local government unit or agency under a qualified mortgage credit certificate program?', 'Is the home your main home, in the area of the government unit that issued the certificate?', 'Was the mortgage interest paid to a related person?'. The third is reversed (Yes is the bad answer) after two where Yes is good; in the capture, answering Yes to all four ends with 'No mortgage interest credit is allowed'.
  - Evidence: mortgage-interest-credit-taxpayer.expanded.png (y~385-632)
  - Recommendation: One confirmation instead of three: 'All of these are true: the certificate is from a state or local housing agency; the home is your main home; you do not pay the mortgage interest to a relative.' (Yes / No - which one is not true?). Keep the detail for the No path. (S11, S26)
- **[High / defect / effort M]** A carried-forward credit can be claimed without a current certificate (the gate says 'or a mortgage interest credit carried forward'), but the certificate questions that follow apply to everyone who answers Yes; a user with only a carryforward must answer questions about a certificate, and a 'No' to any of them hides the carryforward section.
  - Evidence: component :70, :77-90 (carryforward section inside *ngIf showCore && !notEligible), gate text :341
  - Recommendation: Split the opening: 'Do you have a mortgage credit certificate for a loan you paid interest on in 2026?' and separately 'Do you have unused mortgage interest credit from earlier years?' Each opens only its own part. Confirm the tax rule with the Form 8396 instructions. (S6, S11)
- **[Medium / language / effort S]** Carryforward labels are positions on last year's form: '2023 credit (line 16 of the 2025 Form 8396)', '2024 credit (line 14 of the 2025 Form 8396)', '2025 credit (line 17 of the 2025 Form 8396)', under the title 'Credit carried forward from earlier years (lines 4-6)'. The line order 16, 14, 17 looks like an error to a reader even if it follows the form.
  - Evidence: component :201-208 (from code, not seen)
  - Recommendation: 'Unused credit from 2023 / 2024 / 2025' with the source line as muted text; show them pre-filled when last year was done here instead of the note about blanks. (S14, S9)
- **[Medium / prefill / effort M]** 'Interest paid on the certified mortgage (Form 1098 box 1)' is typed again; the fallback note says 'Left blank, the 8,400.00 of home mortgage interest on Deductions is used.' - a good idea shown as a condition on an empty box. 'Whole mortgage loan amount' and 'Loan amount on the certificate' are needed only when the certificate covers part of the loan.
  - Evidence: component :137-152 (from code, not seen)
  - Recommendation: Show the interest filled in from Form 1098 / the deductions screen with its source and 'change'. Ask 'Does the certificate cover the whole loan?' and reveal the two loan amounts only on No. (S9, S6, S26)
- **[Medium / reveal / effort S]** Rare items are open by default in the eligible state: 'Was the certificate reissued during 2026 (after a refinance) at a different rate?', 'Interest on the covered loan, if figured yourself', 'Your share of the home, if it has another owner', and the whole section 'Other mortgage credit certificates in 2026' with its 60-word note ('Only if you had another certificate this year - for example for a new main home bought after moving. The interest above is for the certificate above only. Each one is figured on its own and added into lines 1 and 3, with a statement for the return.').
  - Evidence: component :121-129, :150-152, :156-197 (from code, not seen)
  - Recommendation: One 'Less common situations' disclosure at the end: refinanced with a reissued certificate; someone other than your spouse co-owns the home; a second certificate this year; you worked out the covered interest yourself. (S6, S21)
- **[Medium / other / effort M]** No result and no warning of the side effect: the credit reduces the home mortgage interest deduction on Schedule A, and a rate over 20% caps the credit at $2,000. The page mentions Schedule A only in the knock-out line ('Schedule A home mortgage interest is not reduced').
  - Evidence: component :84-86; no result line in the template
  - Recommendation: Result line: 'Credit: $1,680 (20% of $8,400). Your mortgage interest deduction is reduced by the same amount.' and the cap when it applies. (S13)
- **[Medium / language / effort S]** Field labels from the form: 'Certificate credit rate (line 2)', 'Name of the issuer', 'Address of the home, if not the address on the return', 'Interest paid in 2026 (line 1)'; and on the spouse copy 'Interest your spouse paid on the certified mortgage, not in the Family Head's amount'.
  - Evidence: component :74, :97-116, :134
  - Recommendation: See label_rewrites; replace 'Family Head' with the person's name. (S14, S20)
- **[Medium / consistency / effort M]** The joint-return spouse copy is a separate sidebar item for one amount that depends on the other spouse's screen ('... not in the Family Head's amount').
  - Evidence: metrics mortgage-interest-credit-spouse.default.json
  - Recommendation: On the main form ask 'Interest your spouse paid on this mortgage that is not already included' in the interest section (joint returns only) and remove the spouse copy for joint returns. (S7, S8)
- **[Low / validation / effort S]** The rate check ('The certificate credit rate can't be less than 10% or more than 50% - check the rate on the certificate. No credit is figured at this rate.') is shown as an amber section note; reissue date and 'Date it was reissued' have no help; the address is one free-text box.
  - Evidence: component :118-120, :123-126, :111-114 (from code)
  - Recommendation: Show the rate error at the field on leaving it; default the address to the return's address with 'The home is at a different address' as a link. (S23, S8)
- **[Low / layout / effort M]** Frame issues shared with siblings: 993 px content, small radios with long questions spanning the full width (up to 780 px lines), help icons pinned to the far right edge 900 px from the radio they explain, static Reset / Save.
  - Evidence: mortgage-interest-credit-taxpayer.expanded.png (help icons at x~1336, radios at x~410)
  - Recommendation: Reading column of about 800 px puts the help icon next to its question; segmented Yes/No; sticky footer. (S2, S4, S17)

## Proposed form

1. **Do you have a certificate?** - shown when: Always (item listed only for people with mortgage interest or a prior-year carryforward)
   - When you bought your home, did a state or local housing agency give you a mortgage credit certificate (MCC)?
   - _The one opening question. A line under it: 'Not sure? It is a separate paper from the housing agency, not your Form 1098.'_
2. **Quick check** - shown when: Step 1 = Yes
   - All of these are true: the certificate is from a state or local government housing agency; you live in the home as your main home; you do not pay the mortgage to a relative. (Yes / No)
   - If No: which one is not true? -> verdict with the reason
   - _One click instead of three for the usual case; knock-out hides step 3-4._
3. **From your certificate** - shown when: Step 2 = Yes
   - Agency that issued the certificate
   - Certificate number
   - Date it was issued
   - Credit rate shown on the certificate (%)
   - Does the certificate cover the whole loan? - if No: loan amount named on the certificate; total amount you borrowed
   - _Order of the certificate. Rate checked at the field (10% to 50%). Copied forward next year._
4. **Mortgage interest for 2026** - shown when: Step 2 = Yes
   - Mortgage interest you paid on this loan (pre-filled from Form 1098 / deductions screen, with 'change')
   - (joint return) Interest your spouse paid on this mortgage that is not already included
   - _Usually nothing to type._
5. **Unused credit from earlier years** - shown when: Last year's return carried a credit (shown filled, read-only with 'change'), or the user answers Yes to 'Do you have unused MCC credit from 2023, 2024 or 2025?' - asked whatever the answer in step 1
   - Unused credit from 2023
   - Unused credit from 2024
   - Unused credit from 2025
   - _Reachable without a current certificate, if the tax rule allows (see cautions)._
6. **Less common situations (closed)** - shown when: User opens it
   - I refinanced and the certificate was reissued in 2026 at a different rate - date, new rate, interest paid after the reissue
   - Someone other than my spouse owns part of the home - my share (%)
   - I had a second certificate in 2026 - number, rate, interest, loan amounts
   - The home is at a different address than my mailing address
   - I worked out the interest on the covered part of the loan myself - amount
7. **Result** - shown when: Rate and interest known
   - 'Credit: $X (rate x interest; limited to $2,000 when the rate is over 20%). Your mortgage interest deduction is reduced by $X. Carried to 2027: $Y.'
   - _S13._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Mortgage interest credit (Form 8396) | Mortgage credit certificate (MCC) credit | Names the thing that decides who this is for. |
| Do you have a mortgage credit certificate (MCC), or a mortgage interest credit carried forward, for 2026? | When you bought your home, did a state or local housing agency give you a mortgage credit certificate (MCC)?  - and separately: Do you have unused MCC credit from earlier years? | Two facts, two questions; plain. |
| Was the certificate issued by a state or local government unit or agency under a qualified mortgage credit certificate program? | Is the certificate from a state or local government housing agency? | Shorter; 'qualified program' in help. |
| Is the home your main home, in the area of the government unit that issued the certificate? | Do you live in this home as your main home? | The location condition follows from the certificate; keep it in help. |
| Was the mortgage interest paid to a related person? | Do you pay the mortgage to a relative instead of a bank or lender? | Plain; note the reversed polarity or fold into one confirmation. |
| Name of the issuer | Agency that issued the certificate | Plain. |
| Certificate credit rate (line 2) | Credit rate shown on the certificate (%) | Tells where to find it. |
| Address of the home, if not the address on the return | (link) The home is at a different address than your mailing address | Hidden unless needed. |
| Interest paid on the certified mortgage (Form 1098 box 1) | Mortgage interest you paid in 2026 on this loan (Form 1098, box 1) | Plain; pre-filled. |
| Loan amount on the certificate / Whole mortgage loan amount | Does the certificate cover the whole loan? - if No: Loan amount named on the certificate / Total amount you borrowed | Yes/no before two amounts most people do not need. |
| Interest on the covered loan, if figured yourself | (Less common) Interest on the part of the loan the certificate covers, if you worked it out yourself | Rare override. |
| Your share of the home, if it has another owner | (Less common) Does someone other than your spouse own part of the home? - your share (%) | Yes/no first. |
| 2023 credit (line 16 of the 2025 Form 8396) | Unused credit from 2023  (muted: 2025 Form 8396, line 16) | Meaning first. |
| Did your spouse pay interest on the certified mortgage that isn't in the Family Head's amount? | Did your spouse pay interest on this mortgage that is not already included above? | No 'Family Head'; asked on the main form. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| A credit for part of the 2026 interest on a mortgage covered by a mortgage credit certificate (MCC) from a state or local government, figured on Form 8396 (Mortgage Interest Credit). Most people have none - you would have received the certificate when you bought the home. | shorten | Only for homeowners who received a mortgage credit certificate (MCC) from a state or local housing agency when they bought their home. Most people have none. |
| No mortgage interest credit is allowed: the interest was paid to a related person. Schedule A home mortgage interest is not reduced. | shorten | No credit: the mortgage is paid to a relative. Your mortgage interest deduction stays as it is. |
| Left blank, the 8,400.00 of home mortgage interest on Deductions is used. | merge | Show $8,400.00 in the box with 'from Standard or itemized deductions - change'. |
| Only if you had another certificate this year - for example for a new main home bought after moving. The interest above is for the certificate above only. Each one is figured on its own and added into lines 1 and 3, with a statement for the return. | move to help | On page (under Less common): 'I had a second certificate in 2026 (for example after moving).' |
| When last year's return was done here and these are blank, they are filled from its Form 8396. | merge | Show the amounts in the boxes with 'from your 2025 return'. |
| On a joint return there is one Form 8396 (Mortgage Interest Credit), on the Family Head's screen. Use this screen only for interest your spouse paid on the certified mortgage that isn't in the Family Head's amount. | cut | (spouse copy removed on joint returns) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole form (sidebar item) | No home mortgage interest on file (no Form 1098, none on the deductions screen) and no carryforward from last year | Form 1098 statements; standard-deductions-taxpayer (already read at component :143); prior-year return (Form 8396 carryforward, already imported) |
| Certificate, interest and 'other certificates' sections | No current certificate (carryforward only) or a knock-out answer | this form's answers (knock-out already implemented) |
| Two loan-amount boxes | The certificate covers the whole loan | new yes/no |
| Reissue fields, co-owner share, second certificate, own computation | Until opened under 'Less common situations' | user choice |
| Carryforward boxes | Last year's return shows none and the user has not said they have any | prior-year return |
| Spouse copy on a joint return | Always (one field moved to the main form) | filing status |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Home mortgage interest paid in 2026 | Form 1098 statement; Standard or itemized deductions; Home office (Form 8829) expense table | Form 1098 / deductions screen (already used as a fallback here) |
| Is this your main home / home address | Identification (address); home sale, home energy and District of Columbia homebuyer screens ask about the main home | One household fact: main home address |
| Unused credit from earlier years | General business credit, Prior-year minimum tax credit and District of Columbia homebuyer credit each have their own carryforward boxes | Each stays with its credit, but imported the same way and shown in one 'from last year' summary |
| Spouse's share of the mortgage interest | Spouse copy of this form; 'Who paid - separate returns' on the deductions screen | Deductions screen / this form once |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Mortgage interest paid | Form 1098 box 1 or Standard or itemized deductions | In the box with source and 'change' (today: a note about leaving it blank) |
| Carryforward for 2023, 2024, 2025 | Last year's Form 8396 done here (already imported when blank) | Visible in the boxes with 'from your 2025 return' |
| Issuer, certificate number, issue date, rate, loan amounts | Last year's entry (the certificate does not change) | Copied forward, 'same as last year - check' |
| Home address | Identification address | Assumed; a link to enter a different one |

## Input speed

- Typical user: A first-time buyer with one certificate covering the whole loan, a Form 1098 on file, no carryforward (estimate).
- Today: Estimate: 4 clicks (gate + 3 eligibility), then about 5 typed values (issuer, number, date, rate, interest or leave blank), 1 more click (reissued: No), and 6-8 rare boxes to read and skip; about 2 screens.
- After: Estimate: 2 clicks, 4 typed values in the first year (issuer, number, date, rate), 0 typed in later years (copied forward; interest from Form 1098); about 1 screen.
- Biggest saving: Carrying the certificate's details forward each year and taking the interest from Form 1098 - from the second year the form needs only a confirmation.

## Quick wins

- Rename to 'Mortgage credit certificate (MCC) credit'.
- Replace 'Family Head' in the spouse copy's title, question and field.
- Rewrite the three carryforward labels as 'Unused credit from <year>' with the line in muted text.
- Show the Form 1098 / deductions interest in the box instead of the 'Left blank ...' note.
- Move 'Other mortgage credit certificates', reissue, co-owner share and own computation under one closed 'Less common situations'.
- Shorten the three eligibility questions; flag that Yes is the disqualifying answer on the third.

## Bigger changes

- Separate 'I have a certificate' from 'I have unused credit from earlier years' so a carryforward-only user is not asked about a certificate.
- One-click eligibility confirmation.
- Copy the certificate details forward every year.
- Result line including the reduction of the mortgage interest deduction.
- Fold the spouse's interest into the main form on joint returns.

## Questions for the owner

- Can a carryforward be claimed in a year with no current certificate interest? The gate implies yes, but the layout forces certificate questions first - confirm the rule and the intended path.
- May the form be hidden when no home mortgage interest is on file?
- May the three eligibility questions be merged into one confirmation?
- Rename to include 'MCC'? The IRS form title is 'Mortgage Interest Credit'.
- Is the capture state 'all gates = Yes' (which ends in 'No credit allowed' here) acceptable for review, or should this form be re-captured with 'related person = No'?

## Possible defects

- Carryforward section is inside the 'eligible certificate' block: a user with only a carried credit must pass certificate eligibility questions to reach it (component :90, :199).
- Third eligibility question has reversed polarity; answering Yes to every question gives 'No mortgage interest credit is allowed'.
- 'Family Head' in user-facing text three times on the joint spouse copy.
- Help icon for 'Other mortgage credit certificates' sits in the section header; the five fields of an added certificate and the reissue date have no help.
- Carryforward labels show lines 16, 14, 17 in that order for 2023, 2024, 2025 - verify against the 2025 Form 8396 (lines 14-17) that each year maps to the right line; internal key names still say '2022/2023/2024 From 2024 Form 8396'.
- The fallback amount is printed without a $ sign ('the 8,400.00 of home mortgage interest').

## Suggestions for the standard

- Add a rule on question polarity: in a run of eligibility questions, Yes always means 'qualifies', or use one combined confirmation.
- Add a rule that facts which do not change year to year (certificate details, home cost, start dates) are copied forward and shown as 'same as last year - check'.
- Add a rule that when a credit changes another figure (here: the mortgage interest deduction), the result line says so.

## Tax wording to verify

- The certificate must be a qualified mortgage credit certificate issued by a state or local governmental unit or agency under a qualified program - certificates from the Federal Housing Administration, Department of Veterans Affairs or Farmers Home Administration, and Homestead Staff Exemption Certificates, do not qualify; the shortened question needs this in help.
- The home must be the main home and located in the issuing jurisdiction; dropping the location clause from the question is safe only if help keeps it.
- 'Related person' has a defined list (spouse, ancestors, lineal descendants, siblings, certain entities) - 'a relative' is an approximation.
- If the rate is over 20% the credit is limited to $2,000 (shared between co-owners other than spouses filing jointly).
- Itemizers must reduce the Schedule A home mortgage interest deduction by the credit - even when part of the credit is carried forward.
- Unused credit carries forward 3 years, used oldest first; verify the per-year line mapping on the 2025 and 2026 Form 8396.
- 'MCC' in the name is a plain-language aid; the IRS title 'Mortgage Interest Credit (Form 8396)' should remain visible as the muted second line.

## Not checked

- Sections 2-5 (certificate, interest, other certificates, carryforward) were NOT in either capture - the 'expanded' capture answered Yes to 'paid to a related person', which hides them. Everything about those sections is from code, not seen.
- Heights and counts for the eligible state are estimates from code (26 possible questions; about 320 words per findings/deductions.md).
- Help popups (1,711 words) not read in full.
- The tax rule on claiming a carryforward without a current certificate was not checked in the IRS instructions.
- yamls/8396-mortgage-interest-credit-taxpayer.yaml not compared field by field; separate-return spouse copy not seen.

