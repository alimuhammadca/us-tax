# Last year 1040

- Tab: taxpayer | Section: Get started | Form id: `prior-year-1040`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-prior-year-1040.component.ts:27 (shell.component.ts:429, sidebar item :1572)`
- Spouse copy: `prior-year-1040 (same id, person='spouse'; shell.component.ts:430)` - Spouse tab title is 'Your spouse's last year Form 1040' and it first asks 'How did your spouse file for 2025?' (Jointly with you / Their own return) with two tiny native radios in a private style. 'Jointly' shows a box that sends the user back to the family-head upload; 'Their own return' opens the same drop zone. From code, not seen (no spouse screenshot captured).
- Purpose: Upload last year's tax return so the app can copy your names, Social Security numbers, address, filing status and dependents instead of you typing them.
- Who needs it: Everyone who filed a return last year and has a copy of it - common (most filers). People filing for the first time skip it.
- Proposed name: **Last year's return** - Upload your 2025 return and we copy your personal details for you.
- Placement: stay - first step of Get started; rename; hide for users whose prior-year return is already in the app

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Short and uncluttered, action inside the first window (drop zone top at about 335 px). But the drop zone and note run the full 993 px card (S2), there is no sticky footer (S4), and Next sits alone on the right with no Back. |
| language | 4 | Plain and friendly ('a clear phone photo works'). Weak spots: sidebar label 'Last year 1040' vs title 'Last year's Form 1040' vs step pill 'Last year 1040'; the skipped message names the wrong next step. |
| sections | 4 | One job per state; the uploaded state is well organised (document left, result right). Three banners can stack. |
| flow | 3 | Good that it is first. But what happens next is muddled: the page promises tax scenarios and sends to carryovers; and after upload there is no single 'Check what we filled in' path through the 4-6 forms that were pre-filled. |
| speed | 4 | This is the biggest time saver in the app (replaces roughly 20-30 typed fields - estimate). It loses points because dates of birth, occupation of dependents etc. still need typing and the user is not walked to exactly those gaps. |
| relevance | 4 | Asked of everyone once, which is right. Nothing irrelevant shown. Returning users in year 2 should not see it at all (their data is already in the app) - not handled, from code. |
| consistency | 2 | Private page styles (own .form-card, own buttons .go-btn / .link-btn, own banners instead of status-banner), no Save/Back bar like other forms, native radios on the spouse copy, title rule differs from Personal forms (S1, S4, S17). |

## Today

First screen a new user lands on (shell.component.ts:2388). A five-step pill bar ('1 Last year 1040 ... 5 Your checklist') sits above a white card with the title 'Last year's Form 1040', a two-line grey note, one large dashed drop zone ('Drag and drop last year's Form 1040 here / or choose a file - PDF, PNG or JPG up to 10 MB - a clear phone photo works'), then a line 'Don't have last year's return, or didn't file one? Skip and enter my information' and a single Next button. After an upload (from code, not seen) the page becomes a two-column view: the document on the left, 'Filled in for you' result cards and 'From last year's numbers' on the right, under one or more amber/red banners. The page is clean and short (856 px), but the sidebar with about 90 other links is fully open beside it.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| (intro + upload drop zone) | always, until a file is uploaded | 1 | One action: upload. The drop zone is 993 px wide - the full card - for one file. |
| Skip row | status = none (nothing uploaded or skipped yet) | 1 | 'Skip and enter my information' is a text link; after skipping a blue box says 'Next, select your tax scenarios' but its button says 'Continue to Prior-year carryovers' (component lines 85-87). |
| Reading your return... | while the upload is processed | 0 | From code, not seen. Says 10 to 30 seconds. |
| Uploaded: document pane + 'Filled in for you' + 'From last year's numbers' | status = uploaded | 0 | From code, not seen. Up to three banners stacked (review, page 1 missing, year mismatch). Result cards link to only 4 forms; spouse and dependents get a grey 'Review on the Spouse tab' hint, not a link. |

Counts: sections 1, questions default 1, questions all open 2, help icons 0, notes 1, words all open 86, height default px 856, height expanded px 856, first question y px 275

## Findings

- **[Medium / defect / effort S]** After Skip the blue box says 'Next, select your tax scenarios.' but the button under it reads 'Continue to Prior-year carryovers' and goes there.
  - Evidence: form-prior-year-1040.component.ts:85-87
  - Recommendation: Make the sentence and the button name the same next step. With the proposed order (carryovers no longer a step) both say 'Continue to What happened in 2026'. (S20, S24)
- **[Low / language / effort S]** Three names for one screen: sidebar and step pill 'Last year 1040', page title 'Last year's Form 1040', spouse title 'Your spouse's last year Form 1040' (ungrammatical).
  - Evidence: screens/get-started/prior-year-1040.default.png; component line 34; shell.component.ts:1572
  - Recommendation: One name everywhere: 'Last year's tax return' (form number second and smaller: 'Form 1040 for 2025'). Spouse: 'Your spouse's 2025 tax return'. (S1, S14, S20)
- **[Low / layout / effort S]** Drop zone, note and skip row stretch across the full 993 px card; at 1920 px it becomes a 1473 px wide dashed box for one file. No reading column.
  - Evidence: data/metrics/prior-year-1040.default.json contentWidth 1057; screenshot
  - Recommendation: Put the intro, drop zone and skip choice in the standard reading column (about 800 px). Keep the two-column document/result view only for the uploaded state. (S2)
- **[Medium / flow / effort S]** The two real choices - upload or skip - have unequal weight: upload is a huge box, skip is a sentence with a text link 20 px below it. A first-time filer who has no prior return must find the link; the primary 'Next' button also moves on without recording a choice (step pill then never gets its tick).
  - Evidence: screenshot; get-started-steps.component.ts isDone('prior-year-1040') needs status != none
  - Recommendation: Offer the choice as one question with two equal answers: 'Do you have your 2025 tax return to hand?' Yes, upload it / No, I'll type my details. Next with nothing chosen = treated as 'No' (recorded as skipped). (S5, S17)
- **[High / flow / effort M]** After a successful upload the user is told to 'review and complete each Personal form' but gets separate small 'Review >' links per result card, and no link at all for spouse or dependents ('Review on the Spouse tab' is plain grey text). There is no ordered 'check these 5 things' path and no list of what is still missing (dates of birth are never on a Form 1040).
  - Evidence: component lines 109-114, 171-194 (from code, not seen)
  - Recommendation: End the uploaded state with one primary button 'Check what we filled in' that walks the pre-filled screens in order and stops on the fields still empty (date of birth, occupation), including the spouse and each dependent. (S8, S24, S26)
- **[Medium / prefill / effort L]** The upload fills only Personal data. It reads last year's AGI, refund etc. ('From last year's numbers') but does not use them: e.g. last year's AGI is needed to e-file, last year's refund/overpayment applied and last year's tax matter for the estimated-tax penalty; and whether Schedule D / Schedule A / Form 8582 pages are present could switch the carryover questions on or off.
  - Evidence: component lines 196-205, 400-414
  - Recommendation: Keep the figures and show them where they are asked later (e-file identity check, Estimated tax payments, Underpayment penalty). Use the presence of schedules in the PDF to decide whether to ask about carryovers at all. (S5, S8, S26)
- **[Medium / relevance / effort M]** A user who used the app last year already has all of this; from code the screen behaves the same every year.
  - Evidence: shell.component.ts:2374-2388 (first session = status none)
  - Recommendation: When a prior-year return exists in the app, replace the page with 'We carried over your details from your 2025 return in TaxBeans' and a 'Check what we carried over' button. (S5, S7)
- **[Low / consistency / effort M]** Private styles: own card, own solid navy '.go-btn', own text '.link-btn', own amber/red '.review-banner' boxes (other forms use status-banner). The bottom bar shows only 'Next' (no Back, no Save) at 1259 px from the left, not sticky.
  - Evidence: component lines 217-360; metrics actionsBar buttons ['Next']
  - Recommendation: Use the shared page frame, shared buttons and the shared message component; show the same sticky Back / Continue bar as every other screen. (S1, S4)
- **[Low / validation / effort S]** Upload errors are good and specific ('That file is larger than 10 MB. Try a smaller scan or a photo.'). A wrong document (not a 1040) is only caught indirectly by the 'We couldn't read page 1' banner, which still leaves the file in place and shows an empty 'Filled in for you'.
  - Evidence: component lines 115-121, 452-472
  - Recommendation: When no name and no SSN were read, say plainly 'This doesn't look like page 1 of a Form 1040' and put 'Upload a different file' and 'Type my details instead' as the two buttons. (S23, S24)
- **[Low / accessibility / effort S]** Hint text is #7B8087 on white / #F8FAFF (about 4.0:1) at 13.6-14.4 px - below 4.5:1. The drop zone is a label with a hidden file input (keyboard reachable, good), but 'choose a file' looks like a link and is a span.
  - Evidence: component lines 228, 252, 91-97
  - Recommendation: Darken hint text to at least 4.5:1; make 'Choose a file' a real button inside the drop zone. (S22, S25)
- **[Medium / other / effort S]** Trust: the user is asked to upload a document full of Social Security numbers with no word on what happens to it (who reads it, where it is kept, how to delete it). Removal exists only after upload.
  - Evidence: screenshot; component lines 58-61, 492-500
  - Recommendation: One short line under the drop zone: what is read, that the file is stored encrypted with the return, and that it can be removed at any time. (S21)
- **[Low / defect / effort S]** Spouse copy comment and code say 'the spouse's own 2024 return' in places while the text uses expectedYear (2025 for TY2026); the fallback text when the year is unknown renders as 'Upload the last year's tax return you filed' (expectedYear() returns the words 'last year's').
  - Evidence: component lines 36, 59, 385
  - Recommendation: Fallback wording should read 'Upload last year's tax return'. Check on a failed state load. (S20)

## Proposed form

1. **Do you have last year's return?** - shown when: always, first visit (hidden when TaxBeans already holds the user's 2025 return)
   - Do you have a copy of the 2025 tax return you filed? - Yes, I'll upload it / No, I'll type my details
   - _One question in the reading column. Neither answer pre-selected. 'No' is recorded as skipped and moves on._
2. **Upload** - shown when: answer is Yes
   - Drop your 2025 tax return here, or choose a file (PDF or a clear photo, up to 10 MB)
   - _One line on privacy below. While reading: 'Reading your return - about 10 to 30 seconds'._
3. **What we filled in** - shown when: upload read
   - (read-only) You: name, SSN, address, filing status
   - (read-only) Your spouse: name, SSN - if on the return
   - (read-only) Your dependents: names, SSNs, relationship - each added as a person
   - (read-only) Still needed from you: dates of birth, occupation - listed by person
   - _Document preview stays on the left. One primary button 'Check what we filled in' walks the pre-filled screens and stops on the empty required boxes. Secondary: Upload a different file / Remove._
4. **Something looks wrong** - shown when: page 1 not readable, or the year is not 2025
   - Upload a different file / Type my details instead
   - _One message at a time, not three stacked banners._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Last year 1040 (sidebar, step pill) | Last year's return | Grammar; 'return' is the word people use. Form number can follow in muted text. |
| Last year's Form 1040 (title) | Start from last year's tax return (Form 1040 for 2025) | Says what the screen does for the user. |
| Drag and drop last year's Form 1040 here | Drop your 2025 tax return here | Names the year so the user picks the right file. |
| Skip and enter my information | I don't have it - I'll type my details | An answer, not a command; equal weight with upload. |
| Continue to Prior-year carryovers | Continue | Do not name an expert screen as the next step. |
| Fill in blanks again | Fill in empty boxes again from this return | 'blanks' is unclear; says the source. |
| Replace file | Upload a different file | Plain. |
| From last year's numbers | Numbers we read from your 2025 return | Clearer source. |
| How did your spouse file for 2025?  Jointly with you / Their own return | Did you and your spouse file one return together for 2025?  Yes, together / No, my spouse filed their own | Yes/No shape, standard control (S17). |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Upload the 2025 tax return you filed and we'll fill in your Personal information - names, Social Security numbers, address, filing status and dependents. You'll review every form afterward. | shorten | Upload the 2025 return you filed. We'll copy your names, Social Security numbers, address, filing status and dependents so you don't have to type them. You check everything afterwards. |
| We filled in what we could read from your return. Please review and complete each Personal form - Form 1040 doesn't show dates of birth, and anything that changed since last year needs updating. We never replace information you already entered. | shorten | We filled in what we could read. Two things to do: add dates of birth (a tax return doesn't show them) and change anything that is different this year. Nothing you typed yourself was changed. |
| We couldn't read page 1 of your return - names, Social Security numbers, address, filing status and dependents are on it. Upload a clear copy of page 1 (or the PDF of the whole return) with Replace file, or enter those details on the Personal forms. | shorten | We couldn't read page 1, where your name and address are. Upload a clearer copy of page 1, or type your details yourself. |
| Keep your 2025 adjusted gross income handy - the IRS uses it to confirm your identity when you e-file. | keep | We saved your 2025 adjusted gross income. The IRS asks for it to confirm who you are when you file online - we'll fill it in for you. |
| No problem - you'll enter your information as you go. Next, select your tax scenarios. You can still upload last year's return below at any time. | shorten | No problem - you'll type your details as you go. You can come back and upload it any time. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole screen | The user's 2025 return was prepared in TaxBeans (prior-year data exists) | Multi-year store keyed by (uid, tax_year); prior-year carryforward bridges already read it |
| Spouse copy of this screen | The family-head upload was a joint return (spouse block was read) | PriorYear1040State.extracted (spouse name/SSN) from the family-head upload |
| 'How did your spouse file for 2025?' | Same as above - the app already knows it was joint | Extracted filing status on the uploaded 1040 |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| How did your spouse file for 2025? (joint / own return) | Implicit in the family-head upload (filing status box on the uploaded 1040) | Derive from the family-head upload; ask on the spouse tab only when no upload exists |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Names, SSNs, address, filing status, dependents | Uploaded 2025 Form 1040 (already done) | On each screen, a small 'from your 2025 return' tag next to pre-filled boxes until the user confirms them |
| Prior-year AGI (for e-file identity check) | Uploaded 1040 line 11 | Read-only line in the future filing step: 'Your 2025 AGI: $x (from your uploaded return)' |
| Prior-year tax and refund applied to this year | Uploaded 1040 lines 24, 36 | Pre-filled on Estimated tax payments with source named, editable via 'change' |
| Whether carryover questions are needed | Presence of Schedule D, Schedule A, Form 8582, Form 1116, Form 6251 pages in the uploaded PDF | Only the matching carryover question is asked later, with 'Your 2025 return has a Schedule D' as the reason |

## Input speed

- Typical user: Married couple with two children who filed last year and has the PDF
- Today: 1 file drop, then 4-6 screens visited by hand to check and to add 4 dates of birth and occupations; about 8 clicks to find them (estimate)
- After: 1 answer + 1 file drop + one guided pass that stops only at the 6-8 empty boxes (estimate)
- Biggest saving: A guided 'check what we filled in' pass instead of hunting through Personal, the Spouse tab and each dependent tab.

## Quick wins

- Fix the skipped message so text and button name the same next step.
- One name: 'Last year's return' in sidebar, step pill and title.
- Add one line on how the uploaded file is stored and that it can be removed.
- Make 'Next' with no choice count as skipped so the step gets its tick.
- Limit the drop zone to the reading column.

## Bigger changes

- Guided 'Check what we filled in' pass across You / Spouse / each dependent, stopping at empty required boxes.
- Use the uploaded return to switch later questions on or off (carryovers, estimated tax, e-file AGI).
- Year-two behaviour: carry details over inside the app instead of asking for an upload.

## Questions for the owner

- Should Next without uploading or skipping be allowed silently (today) or be treated as 'I'll type my details'?
- May the upload create the spouse and dependent persons automatically and open them for confirmation (it fills their forms today, but the user finds them only via tabs)?
- Is it acceptable to keep last year's amounts (AGI, tax, refund) for later screens, or must the upload be used for personal details only?

## Possible defects

- Skipped state: sentence says 'Next, select your tax scenarios' but the button goes to Prior-year carryovers (component lines 85-87).
- When the state fails to load, expectedYear() falls back to the words 'last year's', producing 'Upload the last year's tax return you filed' (line 59 + 385).
- LINKABLE_FORMS (line 12) includes third-party-designee-taxpayer but not digital assets etc.; spouse and dependent result cards have no link, only a hint - the user cannot jump to them.
- The step pill for this page only ticks after upload or skip; pressing Next alone leaves step 1 unticked forever (get-started-steps.component.ts isDone).

## Suggestions for the standard

- Add a rule for upload screens: one drop zone in the reading column, a privacy line, and one 'check what we read' action after reading.
- Add a rule that a screen with a choice between two paths presents them as one question with equal answers, not a big control plus a small skip link.
- Add a rule for pre-filled values from an uploaded document: tag the source at the field until the user confirms it (extends S9 beyond statements).

## Tax wording to verify

- Prior-year AGI for e-file identity is the AGI on the return as originally filed (not an amended figure); if wording is added, keep 'as originally filed'.
- The uploaded return's filing status must not be copied blindly: marital status is decided on December 31, 2026 - present it as 'last year you filed as ...; is that still right?'

## Not checked

- Uploaded, reading, year-mismatch and page-1-missing states: from code, not seen (no screenshots).
- Spouse copy: from code, not seen.
- Quality of the extraction itself and behaviour with multi-page scans.
- 1366 and 1920 widths for this screen (no captures).
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

