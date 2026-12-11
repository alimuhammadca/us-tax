# Filing status

- Tab: taxpayer | Section: Personal | Form id: `filing-status`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-filing-status-taxpayer.component.ts:88 (template 92-460; MFS panel components/persistent-mfs-toggle-panel.component.ts:33; shell.component.ts:435, sidebar item :961; person tabs shell.component.ts:351-405, 2446-2499)`
- Spouse copy: `filing-status-spouse (form-filing-status-spouse.component.ts)` - On a joint return the spouse screen is an empty stop: a grey box 'The spouse's filing status only applies when the Family Head files separately (Married filing separately or Head of household). Set the Family Head's filing status first.' with Prev / Save / Next (screens/spouse/filing-status-spouse.default.png). When the household files separately it asks 'Spouse's filing status *' (Married filing separately / Head of household), 'Did the spouse pay more than half the cost of keeping up their own home for 2026? *' and a qualifying person's name. It speaks about 'the spouse' and 'the Family Head' in the third person.
- Purpose: Decide how you file: single, married filing together, married filing separately, or as head of a household - this sets your tax rates and standard deduction.
- Who needs it: Everyone - common. The follow-up questions matter only to married people filing separately, heads of household, widowed filers and registered domestic partners (occasional to rare).
- Proposed name: **Marital and filing status** - A few facts about your marriage and household decide how you file.
- Placement: stay in Personal but move it to second position (after your own details, before address is not required) and rename 'Marital and filing status'; absorb the household step (add spouse / dependents) that no form owns today

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | One 943 px dropdown in a box in a card; title three times; the only question starts at 340 px although nothing useful is above it. A second panel hangs below the action bar. Width is 'none' (993 px content) against the 760-860 px standard. |
| language | 2 | Options are the IRS's own terms with no explanation in view; later labels are paper-form text ('If you checked the HOH or QSS box...', 'Alien / dual-status spouse as a U.S. resident only'), abbreviations (MFS, HOH, QSS, AGI) and 'Family Head'. The living-arrangement and marital answers are well written. |
| sections | 2 | Everything - status, marriage facts, community property, a domestic-partner worksheet, head-of-household tests - is in one untitled run inside one section. The MFS panel is outside the form and after the buttons. |
| flow | 2 | The order is upside down: the user must pick the legal conclusion (filing status) first, then is asked the facts (were you married, did you live together) that decide it, and is told off when they conflict. The spouse is never created or linked here. |
| speed | 3 | For a single person: one dropdown plus one radio - fast. For a married couple the screen is fast too but leaves the real work (adding the spouse) undiscovered. MFS users type the spouse's name and SSN twice. |
| relevance | 3 | Gating by status is thorough (good) and the community-property answer is pre-filled from the address (good, with the source shown). The MFS panel and its green button are shown to people with no spouse. |
| consistency | 2 | Card-in-card with a Clear link for a single dropdown (S10); stacked native radios, plain number inputs for percentages and money (S15, S17); green button used nowhere else; this form has a 920 px max width in its styles while Identification/Address have none. |

## Today

A white card titled 'Filing status', a rule, a two-line note, then a bordered box also titled 'Filing status' with a 'Clear' link, holding one 943 px wide dropdown labelled 'Filing status *' ('Select filing status'). The six choices are IRS terms, the sixth being 'Married filing jointly (nonresident spouse treated as resident)'. Depending on the choice, up to 26 more boxes appear in the same box with no sub-headings (from code, not seen: the expanded capture is identical to the default because no status was picked). Below the Prev / Save / Next bar sits a second grey panel shown to everyone: 'File as married filing separately (MFS)?' with four lines of text and a green button 'Generate separate returns for both spouses'. The page does not mention the spouse: choosing a married status does not add one, and 'Add spouse' is a small button in the top-right bar.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Filing status (single section) | always | 1 | Dropdown of 6 IRS terms. Title appears three times within 220 px (page h3, section h4, field label). |
| (MFS) Spouse's full name / Spouse's SSN or ITIN | status = Married filing separately | 2 | Re-asks what the spouse's Identification screen holds. |
| (Single / HOH) Were you married for 2026? | status = Single or Head of household | 1 | Three long radio answers; answering 'Yes: married' under Single produces an error telling the user to pick another status. |
| (Married HOH) nonresident alien spouse; when you lived in the same home; legal separation | HOH + married; MFS; 'part of the year' answer | 3 | Four-option stacked radio; conflict errors inline. |
| (MFS) Community property state + five percentage boxes | status = MFS; then answer Yes | 6 | Pre-answered from the addresses with a hint. Percent boxes are plain number inputs with labels up to 118 characters. |
| (QSS) Date your spouse died | status = Qualifying surviving spouse | 1 | Warning if the year is not 2024 or 2025. |
| (Single / HOH, unmarried) Registered domestic partner block | address in NV, WA or CA or no address yet; then Yes | 10 | Partner name, SSN, two percentages, five money amounts - a Form 8958 worksheet inside the filing status screen. |
| (HOH / QSS) qualifying child's name; paid more than half the cost of the home | status = HOH or QSS | 2 | Label copied from the paper form: 'If you checked the HOH or QSS box, enter the child's name if the qualifying person is a child but not your dependent'. |
| (6th option) Name of spouse (Alien / dual-status spouse as a U.S. resident only) | status = MFJ (nonresident spouse treated as resident) | 1 |  |
| File as married filing separately (MFS)? (panel below the action bar) | always, for everyone | 1 | Green action button; creates two separate returns. Shown to single users with no spouse. |

Counts: sections 2, questions default 1, questions all open 27, help icons 27, notes 12, words all open 650, height default px 856, height expanded px 856, first question y px 340

## Findings

- **[High / flow / effort M]** The screen asks for the answer before the facts: a dropdown 'Filing status *' with six legal terms comes first; only after choosing 'Single' does the app ask 'Were you married for 2026? *', and a married user then reads the error 'Married people can't file as single. Choose married filing jointly or married filing separately...'.
  - Evidence: screens/personal/filing-status.default.png; template lines 109-170; maritalConflict getter
  - Recommendation: Ask the facts first (marital situation on December 31, then at most two follow-ups) and let the app propose the filing status with a one-line reason; the user confirms or picks another allowed status. (S5, S11)
- **[High / other / effort M]** PERSON TABS - spouse: choosing 'Married filing jointly' does nothing about the spouse. A spouse exists only if the user notices the outline button 'Add spouse' at the top right of the content area, which creates an unnamed 'Spouse' tab and jumps to the spouse's Identification. Nothing on this screen says so; the first sign is likely a message at compute time or on the checklist (exact message not checked).
  - Evidence: shell.component.ts:381-390 (button), 2446-2450 (addSpouse just pins a tab); filing-status template has no spouse link for MFJ; screens/shell/person-tabs.spouse-added.png
  - Recommendation: When a married status is chosen, show the next step in place: 'Now add your spouse's details' (button) or, if they exist, 'Your spouse: Maria Tester - change'. Create the spouse from this answer, not from a toolbar button. (S8, S24)
- **[High / other / effort L]** PERSON TABS - dependents: 'Add dependent' (same top-right bar) opens 'Dependent (new)', a 2,100 px form with about 56 possible questions, and collapses the sidebar to a single 'Personal > Dependent' entry. The person appears as a tab only after a successful save; until then there is no tab for the draft. Head-of-household eligibility on this screen depends on a dependent, but the only pointer is inside a warning: 'claim them on the Dependents form, or enter their name above'.
  - Evidence: tiles/forms/start_personal/draft__dependent.default.t1.png; shell.component.ts:2452-2460; template line 436
  - Recommendation: Add a household step ('Who is on your return?') listing You, Spouse and children/dependents with 'Add' rows; adding a child starts with four basics (name, date of birth, relationship, months lived with you) and saves at once. Link to it from the head-of-household questions ('Your qualifying person: Emma - change'). (S5, S6, S12)
- **[High / other / effort M]** PERSON TABS - removing and naming: the red 'Delete selected' button sits next to the two Add buttons and acts on whichever tab is active (disabled on the first tab). Its dialog is titled 'Remove?' and says 'Remove the spouse? This clears the spouse profile data.' The first tab is called 'Family Head' until a first name is saved; the inactive tabs are plain text with no outline ('E2E   Spouse'), so they do not look clickable. Clicking a tab always jumps to that person's Identification.
  - Evidence: screens/shell/dialog.delete-spouse-confirm.png; screens/shell/person-tabs.spouse-added.png; shell.component.ts:395-403, 2465-2499, 2518-2524; personal.md PE-8; shell_journey SH-20/21
  - Recommendation: Put 'Remove <name> from this return' on the person's own details screen, with a dialog that lists what is deleted (details, documents, answers) and offers undo. Tabs: visible tab shapes, the person's name plus role ('Maria (spouse)'), and stay on the same screen when switching person where a copy exists. (S12, S20, S24)
- **[High / relevance / effort S]** The panel 'File as married filing separately (MFS)?' with the green button 'Generate separate returns for both spouses' is shown to every user, including single people with no spouse (comment in code: 'hosted unconditionally so users without a spouse see an informative backend error'). It sits below Prev / Save / Next, so it reads as an afterthought and competes with the dropdown option 'Married filing separately'.
  - Evidence: screenshot (panel at y=562-766); template lines 453-458; panel component
  - Recommendation: Show a 'compare filing together vs separately' offer only to married users, as a link beside the status choice; remove the second way of choosing the same thing. (S7, S10)
- **[Medium / language / effort S]** Panel text is insider language: 'MFS produces two separate returns...', 'income-driven student-loan repayment plans favor lower individual AGI', 'it figures the joint return and both separate returns', 'The head's return and the spouse's return each appear in your Tax Return picker, alongside the household's original primary return.'
  - Evidence: persistent-mfs-toggle-panel.component.ts:36-78
  - Recommendation: Plain: 'Most couples pay less filing together. Want us to work out both ways and show the difference?' One button: 'Compare both ways'. (S20, S21)
- **[Medium / defect / effort M]** The sixth dropdown option 'Married filing jointly (nonresident spouse treated as resident)' is not a filing status; it is a choice made by a couple filing jointly. Its follow-up label is 'Name of spouse (Alien / dual-status spouse as a U.S. resident only)'.
  - Evidence: utils/form-utils.ts:3-4; template lines 440-446
  - Recommendation: Keep five statuses. Ask 'Is your spouse a nonresident of the U.S. for tax purposes?' as a follow-up for married filers, and take the spouse's name from the spouse's details. (S8, S14)
- **[Medium / prefill / effort M]** Married filing separately asks 'Spouse's full name (Married filing separately only)' and 'Spouse's SSN or ITIN (Married filing separately only)' although the spouse tab's Identification holds first name, last name and SSN; the domestic-partner block asks the partner's name and SSN; the QSS date of death duplicates the spouse Identification's date of death and the screen then reports a conflict between the two ('Correct one of them').
  - Evidence: template lines 128-149, 292-305, 328-361; spouseDeathConflict getter
  - Recommendation: Show the spouse's name and SSN read-only from the spouse's details with a 'change' link; ask the date of death in one place only. (S8)
- **[Medium / sections / effort M]** Up to 26 follow-up boxes appear in the one section with no sub-headings: marriage facts, community property percentages, a ten-field registered-domestic-partner income worksheet, head-of-household tests.
  - Evidence: template lines 128-446; personal.md PE-23
  - Recommendation: Three titled sub-groups revealed in turn: 'Your marriage in 2026', 'Your home and the people in it' (head of household / surviving spouse), 'Community property' (own section, MFS or domestic partners only, amounts moved to a separate screen named for it). (S6, S10)
- **[Medium / language / effort S]** Paper-form and abbreviation leaks: 'If you checked the HOH or QSS box, enter the child's name if the qualifying person is a child but not your dependent'; 'Share of the wages, unemployment compensation and state income tax refunds that is community income (%) - usually 100'; warning text 'claim them on the Dependents form'; 'This will be checked again when the tax return is generated'.
  - Evidence: template lines 251, 402, 436
  - Recommendation: Rewrite as questions: 'Is the child who makes you head of household someone you are not claiming as a dependent? What is their name?'; 'How much of your wages is shared (community) income? Usually 100%'. (S14, S20)
- **[Medium / layout / effort S]** Title 'Filing status' three times (h3 at y=125, section h4 at y=280, label at y=379); a 'Clear' link for a single dropdown; the dropdown is 943 px wide for values of at most 61 characters; first control at y=340 px after 215 px of title, rule and note.
  - Evidence: data/metrics/filing-status.default.json headings and controls; screenshot
  - Recommendation: One title; no inner box; show the choices as five visible option rows with a one-line meaning each (no dropdown), in the reading column. (S1, S2, S10, S15)
- **[Medium / consistency / effort M]** Controls differ from the standard and from siblings: stacked native radios with long labels; Yes/No as small radios; percentages and money as bare number inputs without % or $ (spinner arrows); SSN masked with an eye icon (good).
  - Evidence: template lines 161-167, 254, 367
  - Recommendation: Segmented Yes/No; option-row list for 3-4 answer questions; percent boxes 96 px with %; money 160 px with $. (S15, S16, S17)
- **[Medium / validation / effort M]** Conflicts are detected well (single vs married, spouse died, head of household while living together) but are shown as red errors after the choice, and each tells the user to go back and pick a different status from the dropdown. Missing answers are named on save ('Saved. Some required fields are not completed yet: Married for the year').
  - Evidence: maritalConflict, hohLivedTogetherError, spouseDeathConflict; utils/saved-status.ts
  - Recommendation: With facts-first order most conflicts cannot occur. Where the user overrides the suggestion, explain in one sentence why a status is not available and offer the valid ones as buttons. (S23)
- **[Medium / speed / effort M]** The note says 'if more than one applies, pick the one that gives you the lowest tax' - the user is asked to do the comparison the app can do (it already has 'Compare filing options' on the Form 1040 preview).
  - Evidence: template line 98; panel text
  - Recommendation: State the usual best choice for the facts given ('Married couples usually pay less filing together') and offer the comparison as one click. (S26)
- **[Low / accessibility / effort S]** Help icons are <i> elements with role=button and tabindex but no keyboard handler (click only); required marker is an asterisk inside the label; the green panel button is the only green primary in the app.
  - Evidence: template line 112
  - Recommendation: Real buttons for help; 'required' conveyed in text; one primary colour. (S18, S25)
- **[Low / relevance / effort S]** The registered-domestic-partner question appears for any unmarried user whose address is not yet filled in ('Asked because your address isn't filled in yet.').
  - Evidence: showRdpQuestion / rdpHint getters
  - Recommendation: Ask it only when the saved address is in Nevada, Washington or California; make sure the address comes before this screen in every path. (S7, S11)

## Proposed form

1. **Were you married?** - shown when: always (pre-selected suggestion shown if last year's return was uploaded: 'Last year you filed as married filing jointly - still right?')
   - On December 31, 2026, were you: Married / Not married (never married, divorced, or legally separated by court order) / Widowed - my spouse died in 2026 / Widowed - my spouse died in 2024 or 2025
   - _Four option rows, none pre-selected, in the reading column. First control inside the first window._
2. **Your spouse** - shown when: Married, or spouse died in 2026
   - (read-only or button) Your spouse: <name> - change / Add your spouse's details
   - Do you want to file one return together (most couples) or separate returns? - Together / Separately / Compare both ways for me
   - _Creates the spouse person. 'Compare' replaces the grey MFS panel. Suggestion line: 'Filing together usually costs less.'_
3. **Living apart** - shown when: Married and (Separately chosen, or user says they did not live with the spouse)
   - In 2026, when did you and your spouse live in the same home? (4 options)
   - (only for 'part of the year') Do you have a written separation agreement or court order, and were you living apart on December 31, 2026?
   - (only if lived apart July-December) Was your spouse a nonresident of the U.S. for tax purposes at any time in 2026?
   - _Decides whether head of household is open to a married person._
4. **Your home and who lives in it** - shown when: Not married, widowed 2024/2025, or married living apart for the last six months
   - Did a child or relative you support live with you for more than half of 2026? - shows the dependents already added, with 'Add a child or other dependent'
   - Did you pay more than half the cost of running your home in 2026?
   - (only if the qualifying child is not a dependent) Name of that child
   - (widowed 2024/2025) Date your spouse died - read-only if already on the spouse's details
   - _Leads to Head of household or Qualifying surviving spouse._
5. **Your filing status** - shown when: enough answered
   - (result) You can file as: Head of household - because you are not married, you pay more than half the cost of your home and Emma lives with you. [Use this]  Other status you may use: Single
   - _S13 result line. User can override among statuses the facts allow; disallowed ones are listed with the reason._
6. **Community property** - shown when: Filing separately (or registered domestic partner) AND permanent home in AZ, CA, ID, LA, NV, NM, TX, WA or WI
   - Is your permanent home in one of these states? (pre-answered from the address, source shown)
   - How much of each kind of income is shared? wages (usually 100%), interest and dividends, your pension, your spouse's pension, partnership and S corporation income
   - _Own section with a title; percent boxes 96 px with %. Partner income amounts for registered domestic partners move to their own screen ('Your partner's shared income')._
7. **Other / less common situations** - shown when: closed disclosure at the end
   - My spouse is a nonresident of the U.S. and we choose to treat them as a resident so we can file together
   - I am a registered domestic partner in Nevada, Washington or California
   - _Never open by default; the RDP line appears only for those three states._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Filing status * (dropdown: Single / Married filing jointly / Married filing separately / Head of household / Qualifying surviving spouse / Married filing jointly (nonresident spouse treated as resident)) | On December 31, 2026, were you: Married / Not married (single, divorced or legally separated) / Widowed (your spouse died in 2026, 2025 or 2024)? | A fact the user knows; the app derives the status. |
| Were you married for 2026? *  - No: never married, divorced, legally separated under a final decree of divorce or separate maintenance, or widowed before 2026 / Yes: married on December 31, 2026 (even if you lived apart or have a written separation agreement) / My spouse died during 2026 | Same three answers, as the first question of the screen, each on its own row with the detail in smaller text beneath | Asked once, first. |
| In 2026, when did you and your spouse live in the same home? * | keep | Clear; keep the four answers. |
| Are you legally separated under a written separation agreement or a decree of separate maintenance, and did you live in different households at the end of 2026? | Do you have a written separation agreement or a court order of separate maintenance, and were you living apart on December 31, 2026? | Shorter; 'court order' explains 'decree'. |
| Spouse's full name (Married filing separately only) / Spouse's SSN or ITIN (Married filing separately only) | (read-only) Your spouse: <name>, SSN ending 1234 - change | Already held on the spouse's details. |
| Do you and your spouse live in a community property state (AZ, CA, ID, LA, NV, NM, TX, WA, WI)? | Is your permanent home in Arizona, California, Idaho, Louisiana, Nevada, New Mexico, Texas, Washington or Wisconsin? | Spell the states; 'community property state' goes to help. |
| Share of the wages, unemployment compensation and state income tax refunds that is community income (%) - usually 100 | How much of your wages is shared with your spouse under state law? (usually 100%) | Short question; scope detail in help. |
| If you checked the HOH or QSS box, enter the child's name if the qualifying person is a child but not your dependent | Name of the child who lives with you but is not your dependent (only if that child is why you qualify) | Not written for the paper form. |
| Did you pay more than half the cost of keeping up your home for 2026? * | Did you pay more than half the cost of running your home in 2026 (rent or mortgage, utilities, food, repairs)? | Examples make it answerable. |
| Name of spouse (Alien / dual-status spouse as a U.S. resident only) | (remove - use the spouse's name from their details) | Duplicate; label is IRS shorthand. |
| File as married filing separately (MFS)? / Generate separate returns for both spouses | Not sure whether to file together or separately? / Compare both ways | Plain; no abbreviation. |
| Are you a registered domestic partner living in Nevada, Washington or California? | keep | Clear. |
| Delete selected (person bar) | Remove <name> from this return | Says what and who. |
| Family Head (tab) | You (until a first name is saved, then the first name) | Not a term anyone uses. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Choose the filing status that applies to you on December 31, 2026. It sets your tax rates and your standard deduction, so if more than one applies, pick the one that gives you the lowest tax. | shorten | Your filing status depends on whether you were married on December 31, 2026 and who lived with you. Answer two or three questions and we'll suggest it. |
| MFS produces two separate returns - one for each spouse - instead of one joint return. It's the right choice when one spouse has large itemized deductions, when income-driven student-loan repayment plans favor lower individual AGI... | move to help | On screen: 'Most couples pay less filing together. We can work out both ways for you.' The reasons for filing separately go to help. |
| Head of household requires that you paid more than half the cost of keeping up your home and that a qualifying person lived with you more than half the year (claim them on the Dependents form, or enter their name above). If these aren't met you should file Married filing separately. This will be checked again when the tax return is generated. | shorten | To file as head of household you must pay more than half the cost of your home, and a child or relative must have lived with you for more than half the year. Add that person under 'People on your return'. |
| Time apart only for work, school, medical care or military service counts as living together. | keep | Time apart only for work, school, medical care or military service still counts as living together. |
| Help: Filing status (368 words) | shorten | A five-row table: status - who it is for - one example. Under 120 words; link 'More detail' for the rest. |
| Help: Married for 2026 (212 words); Paid more than half the cost of keeping up your home (247 words) | shorten | What counts, what does not, one example each - under 80 words. |
| Answered from your address in New York, which is not a community property state. Change it if your permanent legal home (domicile) is in one of the states listed. | keep | Answered from your address (New York). Change it if your permanent home is in one of these states. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Grey 'File as married filing separately (MFS)?' panel and its green button | User is not married / no spouse on the return | marriedForYear / filingStatus on this form; shell.showSpouseTab() |
| Spouse name and SSN boxes (MFS), alien spouse name, partner name | Spouse details exist - show read-only | identification-spouse form (PersonalDataService.getSpouseIdentificationForm) |
| Date your spouse died (QSS) | Spouse date of death already saved | identification-spouse spouseDateOfDeath (already loaded by loadSpouseDeathDate) |
| Community property question and percentages | Both addresses are outside the nine states (show one line 'Not a community property state - from your address') | address-taxpayer / address-spouse state (already read by loadAddressStates) |
| Registered domestic partner question | Address saved and not in NV, WA or CA; or user is married | address-taxpayer state; marriedForYear |
| Head-of-household questions | Married and lived with spouse during the last six months of the year | livingArrangement answer |
| Qualifying child's name box | A dependent who lived with the user more than half the year exists | dependents list (months lived with you) |
| Spouse tab's Filing status screen | Household files jointly (today it is an empty stop) | filing-status filingStatus |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Are you married? | Tax scenarios card 'I'm married'; 'Add spouse' button; last-year upload | This screen (step 1) |
| Spouse's name and SSN | Spouse tab Identification; MFS boxes here; alien spouse name here | Spouse's details |
| Date the spouse died | Spouse Identification 'date of death' | Spouse's details (or here when there is no spouse person), never both |
| Nonresident spouse | Tax scenarios 'My spouse is not a U.S. citizen or resident'; spouse Identification citizenship question; 6th dropdown option | Spouse's details, used here |
| Main home / state | Address | Address (already reused here - keep) |
| Paid more than half the cost of the home | Spouse filing status copy; Earned income credit and Dependent screens ask related residency facts | This screen |
| File separately | Dropdown option and the MFS panel button on the same page | One choice in step 2 |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Marital situation and filing status | Uploaded 2025 Form 1040 filing status | 'Last year: married filing jointly. Still right for December 31, 2026?' - not pre-selected silently |
| Spouse name / SSN | Spouse's details or uploaded return | Read-only line with 'change' |
| Community property answer | Address state(s) - already done | 'Answered from your address (Texas)' |
| Qualifying person | Dependents list with months lived with you | 'Emma (daughter, lived with you 12 months)' |
| Suggested status | The answers on this screen | Result line with the reason |

## Input speed

- Typical user: Married couple filing together
- Today: 1 dropdown pick + Save (2 clicks) here, then must discover 'Add spouse' (1 click) and type 5 required spouse fields on another tab; reads 6 terms and a 4-line panel (estimate)
- After: 1 click 'Married', 1 click 'Together', then the spouse's details open directly (pre-filled from last year's return when uploaded)
- Biggest saving: Linking the married answer to creating the spouse removes the hunt for 'Add spouse' and the compute-time error; facts-first removes wrong picks and their error loops.

## Quick wins

- Hide the MFS panel for users without a spouse and move it above the action bar.
- Remove the duplicate titles and the 'Clear' link; show the five statuses as option rows with a one-line meaning.
- After a married status is saved, show 'Add your spouse's details' as a button on this screen.
- Show spouse name/SSN read-only when the spouse's details exist.
- Rewrite the paper-form labels (HOH/QSS box, Alien / dual-status).
- Rename 'Delete selected' and its dialog; name the person.
- Ask the domestic-partner question only for NV, WA, CA addresses.

## Bigger changes

- Facts-first interview with a suggested status and reason.
- A household step that creates spouse and dependents (replaces the Add buttons).
- Community property and domestic-partner amounts as their own conditional screen.
- Built-in 'together vs separately' comparison replacing the MFS panel.

## Questions for the owner

- May the app suggest the filing status from facts (user confirms), instead of asking for the status first?
- Should a married answer create the spouse person automatically and open their details next?
- Where should adding dependents live in the redesigned flow - a household step in Get started, or inside this screen?
- Is the 'nonresident spouse treated as resident' election to stay as a sixth status or become a follow-up question?
- When a spouse is removed, should the spouse's income screens and documents be deleted too (today only four profile fields are cleared, from code)?

## Possible defects

- Removing the spouse saves blanks for first name, last name, SSN and date of birth only (shell.component.ts:2472); the spouse's other screens and statements appear to remain stored - verify they do not leak into a later joint return.
- A failed dependent delete is only logged to the console (shell.component.ts:2494-2498); the user sees nothing.
- The empty 'Spouse' tab is remembered in the browser's local storage (ui.spouseTabPinned); on another computer it is gone until spouse data exists.
- MFS panel is shown to users with no spouse by design and returns a backend error when pressed.
- Help icons are focusable but have no keyboard activation (click handler only).
- The expanded capture equals the default capture, so none of the 26 conditional boxes were captured - their layout is unverified.

## Suggestions for the standard

- Add a rule: when a decision follows from facts, ask the facts and show the decision as a result with its reason (never ask the user for the legal category first).
- Add a rule for people on the return: one household list is the only place to add or remove a person; removal lists what is deleted.
- Add a rule for 3-5 answer questions: visible option rows with a one-line meaning; dropdowns only for long lists (state, country).
- Add to S10: no panels after the action bar.

## Tax wording to verify

- Marital status is determined on December 31; a spouse who died during 2026 means married for the whole year (joint or separate return) - keep that option distinct from widowed in 2024/2025 (qualifying surviving spouse, which also needs a dependent child and the home-cost test).
- 'Not married' must include legally separated under a decree of divorce or separate maintenance; a written separation agreement alone does not make a person unmarried.
- Head of household for a married person requires living apart for the last six months AND a qualifying child (not any relative) AND paying more than half the home cost; plain wording in step 4 must not loosen these tests.
- Suggesting 'filing together usually costs less' must stay a suggestion; some situations (liability for the spouse's tax, income-driven loan plans) favour separate returns.
- Community property 'permanent home' means domicile, not mailing address; keep the word in help.
- The nonresident-spouse election requires a signed statement attached to the return the first year it is made - if it becomes a follow-up question, say so.

## Not checked

- All conditional branches (MFS, HOH, QSS, RDP, community property, nonresident election): from code, not seen - the expanded screenshot shows no status chosen.
- Behaviour of 'Generate separate returns for both spouses' and the enabled state.
- The full Dependent form (dependent batch) - only the first tile of the new-dependent capture was viewed.
- Filing status YAML (yamls/filing-status.yaml) was not compared line by line.
- The 26-box count is taken from personal.md PE-23 and the template; not measured.

