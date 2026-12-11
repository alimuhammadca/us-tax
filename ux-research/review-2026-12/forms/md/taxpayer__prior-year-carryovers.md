# Prior-year carryovers

- Tab: taxpayer | Section: Get started | Form id: `prior-year-carryovers`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-prior-year-carryovers.component.ts:39 (shell.component.ts:456, sidebar item :1574)`
- Spouse copy: `prior-year-carryovers (same id, person='spouse')` - Same list; text says 'your spouse's 2025 return'; links open the spouse's copy of each form; the Form 8990 row shows 'Entered once for the household, on the Family Head tab' instead of a link. From code, not seen.
- Purpose: A signpost page: it lists the losses, deductions and credits that could be left over from last year's return and links to the screen where each one is typed in.
- Who needs it: Only people whose 2025 return left something unused: a capital loss over $3,000 (occasional), rental/passive losses (occasional among landlords), charity over the limit, foreign tax credit, business items (rare), AMT versions (very rare). Most wage earners need none of it.
- Proposed name: **Left over from last year** - Losses, deductions or credits you could not fully use on your 2025 return.
- Placement: move to the end of Incomes/Deductions as a conditional step ('Left over from last year'), or merge each question into its owning form's first question - it is not a start-up step; reason: it needs facts the app only has after the user has said what applies to them

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 3 | Tidy rows inside a 60rem column (the only Get started page with a max width). But the row label is on the left edge and its only action is a green text link about 700 px to the right; the circle looks like a radio but is a 'reviewed' toggle. |
| language | 2 | Row names are tax-professional terms; every source line is a form and line number. A non-expert cannot tell whether any row is theirs. Help texts are accurate but 60-110 words of IRS prose each. |
| sections | 3 | Four groups are logical to an accountant. The AMT group is a duplicate of rows above for a tiny audience and should not be at the same level. |
| flow | 2 | Second screen of the whole product for every user, before the app has asked anything about them. Clicking a link leaves the wizard for a long form elsewhere with no promise of a way back to this list (a 'Back to' bar exists only from code). |
| speed | 2 | The page asks the user to read 15 expert rows to conclude 'none'. A user with a capital loss must click through to Capital gain/loss, open the right gate there, and type amounts the app may already know from last year's PDF. |
| relevance | 1 | All 15 rows shown to everyone: farm rental, §163(j), at-risk and AMT rows to a W-2 employee. No 'None of these' exit. The app knows nothing yet at this step, so it cannot hide anything - the step is in the wrong place. |
| consistency | 2 | Own progress bar style (indigo) vs the checklist's green bar; 'reviewed' counter that resets; green links unlike any other link colour in the app; h3 used for group titles; private styles (S1, S10). |

## Today

Step 2 of Get started, shown to every user straight after the upload page. A title, a three-line grey intro, a progress bar reading '0 of 15 reviewed', then four groups (Losses carrying forward 7 rows, Deductions 3, Credits 3, AMT 2). Each row is a hollow circle, a bold expert name ('Suspended at-risk business loss', 'Business interest disallowed under §163(j)'), a grey source line ('From your 2025 Form 6198 (per business)'), a help '?', and a green text link on the far right naming another screen ('QBI deduction ->'). A four-sentence footnote about spouses closes the page, then Prev / Next. The page holds no data: the circles are remembered only until the page is left.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Losses carrying forward | always | 7 | Capital loss, NOL, passive rental, passive K-1, farm rental, at-risk, QBI loss. |
| Deductions carrying forward | always | 3 | Charity over the limit, §163(j) interest, home-office. |
| Credits carrying forward | always | 3 | Foreign tax credit, general business credit, prior-year minimum tax credit. |
| Alternative Minimum Tax (AMT) carryovers | always | 2 | 'Enter these only if you filed Form 6251 for 2025 and your AMT figures differ from the regular ones.' |

Counts: sections 4, questions default 15, questions all open 15, help icons 15, notes 6, words all open 450, height default px 1759, height expanded px 1759, first question y px 406

## Findings

- **[High / relevance / effort M]** Every new user meets, as the second screen of the product, rows such as 'Net operating loss (NOL) carryforward', 'Unused passive losses on a K-1 activity', 'Business interest disallowed under §163(j)', 'AMT suspended passive loss'.
  - Evidence: tiles/forms/start_personal/prior-year-carryovers.default.t1.png; component lines 136-209
  - Recommendation: Remove this page from the opening steps. Ask one plain question later ('Was anything left over from last year's return?') only when the user's situation makes it possible, and show only the rows that match their answers so far. (S5, S6, S7)
- **[High / language / effort S]** Row names and source lines are written for preparers: 'Suspended at-risk business loss - From your 2025 Form 6198 (per business)'; 'Qualified business (QBI) loss carryforward - From your 2025 Form 8995, lines 16 and 17 (or Form 8995-A)'.
  - Evidence: component lines 141-206
  - Recommendation: Lead with the situation in plain words ('You lost more than $3,000 on investments last year'), keep the form and line as a muted 'where to find it' line. (S14, S20)
- **[High / flow / effort S]** No way to say 'none of these apply'. The bar reads '0 of 15 reviewed'; the only ways to raise it are to click 15 circles or open 15 forms. Pressing Next with 0 reviewed is allowed but the page looks unfinished, and the step pill never gets a tick whatever the user does.
  - Evidence: screenshot ('0 of 15 reviewed'); get-started-steps.component.ts isDone() has no case for prior-year-carryovers (shell_journey SH-11)
  - Recommendation: Replace the counter with a single answer: 'Nothing was left over from last year' / 'Yes, something was'. Save that answer; tick the step from it. (S5, S24)
- **[Medium / defect / effort S]** The 'reviewed' marks live only in memory: leave the page (which every link does) and come back, and the bar is back to '0 of 15 reviewed'.
  - Evidence: component line 129 (signal, never saved) and line 230-235
  - Recommendation: Either save the marks with the return or remove them; a progress aid that resets is worse than none. (S24)
- **[High / prefill / effort L]** The page says 'this page only takes you there' - every amount must be found on last year's paper and typed on another form. Where the 2025 return was prepared in TaxBeans the app already carries these automatically (21 carryforward bridges), and the page does not say so, so those users may type them a second time.
  - Evidence: component intro lines 47-51; CLAUDE.md carryforward bridges
  - Recommendation: When last year's return is in the app, replace the list with a read-only summary 'We carried these over for you' with amounts. When a PDF was uploaded, read the carryover lines (Schedule D lines 16/21, Form 8582, Form 1116 Schedule B) and offer them for confirmation. (S8, S9, S26)
- **[Medium / layout / effort M]** Each row's action is a green text link at the far right ('Standard/itemized deductions ->'), 500-700 px from the label it belongs to; the link names a destination screen the user has never seen. The left circle looks like a radio button but toggles 'reviewed'.
  - Evidence: tile t1: label x=414, link right edge x=1316
  - Recommendation: Turn each row into a Yes/No question; on Yes show the amount boxes right there (or a button 'Enter it' next to the question). Drop the circle. (S10, S17)
- **[Medium / flow / effort M]** A link drops the user into a long form (for example Capital gain/loss) where the carryover boxes sit behind that form's own gates; nothing on arrival points at the carryover box.
  - Evidence: component goTo() line 230 sets the form only
  - Recommendation: Ask for the carryover amounts on this page and store them in the owning form's fields, or open the owning form scrolled to and highlighting the carryover question. (S6, S26)
- **[Low / language / effort S]** Link names do not match the sidebar: 'Other income' (sidebar 'Other incomes'), 'Rental income' ('Rental & royalty income'), 'Home office (actual)' ('Home office (Form 8829)'), 'QBI deduction' ('Qualified business income deduction'), 'Form 8990' ('Business interest limit (Form 8990)'), 'Standard/itemized deductions' ('Standard or itemized deductions').
  - Evidence: component 'where' values vs screens sidebar text
  - Recommendation: Take the names from the sidebar data so they cannot drift. (S20)
- **[Low / language / effort S]** Spelling mix: the page says 'carryover', 'carryforward' and 'carrying forward' for the same idea ('Capital loss carryover', 'NOL carryforward', 'Losses carrying forward'); the footnote says 'the Family Head tab'.
  - Evidence: component lines 138-206, 75
  - Recommendation: One word in user text: 'left over from last year' in questions, 'carryover' as the single technical term in help. Replace 'Family Head' with the person's name. (S20)
- **[Medium / sections / effort S]** The AMT group repeats two rows above for people who filed Form 6251 with different AMT figures - a very rare case shown at the same weight as capital losses.
  - Evidence: tile t2
  - Recommendation: Move to a closed 'Less common' disclosure, shown only if the user said they paid alternative minimum tax or had incentive stock options. (S6, S7)
- **[Low / accessibility / effort S]** Source lines and blurbs are #777/#666 at 12.8-13.6 px (about 4.5:1 or less); the footnote is 12.8 px grey over four lines; group titles are a second h3 under the page h3.
  - Evidence: component lines 97-112
  - Recommendation: Raise small text to at least 14 px and 4.5:1; use h4 for groups. (S19, S22)
- **[Medium / other / effort M]** Missing carryovers a user might expect: adoption credit, residential energy credit (Form 5695), mortgage interest credit (Form 8396), DC homebuyer credit (Form 8859), investment interest (Form 4952), §179, Form 4797 nonrecaptured §1231 losses, excess business loss. Several of these have input screens in the app.
  - Evidence: component list vs sidebar forms (Form 8859, 4952, 8396 screens exist)
  - Recommendation: Whatever replaces this page should be generated from the list of carryover fields the app supports, so the list cannot fall behind.

## Proposed form

1. **What we already know** - shown when: 2025 return was prepared in TaxBeans, or carryover lines were read from the uploaded PDF
   - (read-only) Carried over from your 2025 return: Capital loss $x; Rental loss (123 Main St) $y ... - change
   - _S8/S9: values shown with source; no questions asked. Page ends here for these users._
2. **One question** - shown when: nothing is known from last year AND the user's answers so far make a carryover possible (see hide rules)
   - Was any loss, deduction or credit left over from your 2025 return? - Yes / No / Not sure
   - _'No' ends the page. 'Not sure' shows a three-line guide: look for Schedule D, Form 8582, Form 1116, Form 8995 in last year's return._
3. **Which ones** - shown when: Yes or Not sure
   - Investment losses over $3,000 you could not deduct?
   - Rental losses you could not deduct?
   - Charity gifts over the limit?
   - Foreign tax you could not take as a credit?
   - (only if the user has a business, farm, K-1 or rental this year or said so) business, farm, K-1, home-office, business-interest and business-credit questions
   - _Each is a Yes/No row. Only rows matching the user's situation are listed; the rest sit under 'Other / less common situations' (closed)._
4. **Amounts** - shown when: a row is answered Yes
   - Short-term loss left over ($)
   - Long-term loss left over ($)
   - (per rental property) loss left over ($)
   - ...
   - _Amount boxes open under the row and are saved into the owning form's existing fields, with 'also shown on Capital gains and losses'. No navigation away._
5. **Other / less common situations** - shown when: closed disclosure at the end
   - Net operating loss from an earlier year
   - At-risk loss (Form 6198)
   - Alternative minimum tax versions (Form 6251 filers)
   - Prior-year minimum tax credit
   - _Never open by default._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Prior-year carryovers | Left over from last year | Plain; 'carryover' is the term to learn, not to start with. |
| Capital loss carryover - From your 2025 Schedule D, lines 16 and 21 | Did you lose more on investments in 2025 than you could deduct (more than $3,000)? (2025 Schedule D, lines 16 and 21) | A question a non-expert can answer; form reference muted. |
| Net operating loss (NOL) carryforward | Did a business or farm loss in an earlier year wipe out all your income, with some loss still unused? | Describes the situation. |
| Unused passive rental losses | Did you have rental losses you were not allowed to deduct in 2025? | Plain. |
| Unused passive losses on a K-1 activity | Did you have losses from a partnership or S corporation (Schedule K-1) that you could not deduct in 2025? | Names the paper. |
| Suspended at-risk business loss | Was part of a business loss disallowed in 2025 because it was more than you had invested (Form 6198)? | Explains 'at risk'. |
| Qualified business (QBI) loss carryforward | Did your business show an overall loss for the 20% business income deduction in 2025 (Form 8995, lines 16-17)? | Plain. |
| Charitable donations over the limit | Did you give more to charity in recent years than you were allowed to deduct? | Carryover can come from up to 5 years back. |
| Business interest disallowed under §163(j) | Was some business loan interest not deductible in 2025 because of the interest limit (Form 8990, line 31)? | No section symbol. |
| Home-office expenses limited by income | Did you have home-office costs in 2025 that you could not deduct because the business earned too little? | Plain. |
| Prior-year minimum tax credit | Did you pay alternative minimum tax (AMT) in an earlier year? | The situation, not the credit name. |
| 0 of 15 reviewed | (remove) | Counter resets and pressures users to open irrelevant rows. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Some amounts from your 2025 return carry into 2026: losses, deductions and credits that were over a limit last year. Go through the list and open each one that applies; skip the rest. Each amount is entered on its own form, so this page only takes you there. | shorten | Sometimes part of a loss, deduction or credit could not be used last year and can be used this year. Most people have none. |
| Each spouse's carryovers are entered on that spouse's tab. On a joint return the two are added together. If you and your spouse filed a joint return for 2025 and file separately for 2026, a carryover from the joint return goes only on the return of the spouse who had the loss or credit... | move to help | Show only to married users: 'Enter each amount under the spouse who had the loss or credit.' The joint-then-separate rule goes to help. |
| Separate AMT versions of the above. Enter these only if you filed Form 6251 for 2025 and your AMT figures differ from the regular ones. | move to help | Inside 'Less common': 'Only if you filed Form 6251 for 2025 with different amounts for the alternative minimum tax.' |
| If your 2025 capital losses were more than the $3,000 limit ($1,500 if married filing separately), the unused part carries over to 2026. You have a carryover if your 2025 Schedule D, line 21, is a loss that is smaller than the loss on line 16... | shorten | What: investment losses over $3,000 ($1,500 if married filing separately) that you could not deduct in 2025. Where: your 2025 Schedule D - line 21 shows a smaller loss than line 16. Don't have it? Your broker's year-end statement or last year's preparer can tell you. Example: lost $8,000, deducted $3,000, $5,000 is left over. |
| Help texts for the other 14 rows (60-110 words each, citing Pub. 536, Form 8582 worksheets, section 163(j)) | shorten | Same three-part pattern: what it is, where to find it on last year's return, what if you don't have it - under 80 words with one example. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Whole page as a start-up step | First-time filer (answered 'No, I'll type my details' and says they did not file for 2025) | prior-year-1040 status = skipped plus a 'did you file last year?' answer (new) |
| Passive rental / farm-rental rows | No rental or farm scenario ticked and no rental/farm form started | TaxScenarioService.selectedIds; saved rental-income / farm-rental forms |
| At-risk, QBI loss, §163(j), home-office, general business credit rows | No self-employment/business scenario ticked, no Schedule C/F/K-1 data | tax scenarios 'business' category; business-income form; K-1 statements |
| Charitable carryover row | User takes the standard deduction and uploaded return had no Schedule A | standard-deductions form; uploaded 1040 pages |
| AMT group | User did not file Form 6251 for 2025 | Uploaded PDF pages, or one question inside 'less common' |
| Form 8990 row on the spouse tab | Always on the spouse tab (household-level form) | component 'household' flag - today it shows a grey sentence instead |
| The joint/separate footnote | User is not married | filing-status form |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Capital loss carryover amounts | Capital gain/loss form (carryover gate) | Capital gain/loss owns the value; this page may collect it but must write to the same fields |
| Passive loss carryovers | Rental & royalty income, Suspended passive losses (Form 8582), Farm rental | The activity's own form |
| Prior-year minimum tax credit / did you pay AMT | Prior-year minimum tax credit (Form 8801) form; the AMT-credit card in the tax scenarios category 'Tax payments, credits & filing' (description cites Form 8801) | Form 8801 screen |
| Charitable carryover | Standard or itemized deductions | Standard or itemized deductions |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| All carryover amounts | Last year's return in TaxBeans (existing carryforward bridges) | Read-only list with amounts and 'from your 2025 return in TaxBeans - change' |
| Capital loss carryover | Uploaded 2025 PDF: Schedule D lines 16 and 21 plus Form 1040 line 15 | Offered for confirmation: 'We worked out $5,000 from your 2025 Schedule D - is that right?' |
| Which rows to ask | Tax scenarios ticked, forms already started, statements on file (K-1, 1099-B) | Only matching rows listed |

## Input speed

- Typical user: W-2 employee with no carryovers (the majority)
- Today: Reads 15 expert rows over 2.2 screens (about 450 words - estimate), then Next; 0 typed
- After: Never sees the page, or answers one Yes/No (1 click)
- Biggest saving: Removing the page from the default path saves every ordinary user two screens of reading they cannot evaluate.

## Quick wins

- Add a 'None of these apply to me' button at the top that ticks the step and moves on.
- Save or remove the 'reviewed' marks; drop '0 of 15 reviewed'.
- Make the step pill tick when the page is answered.
- Use the sidebar's own labels for the links.
- Close the AMT group behind 'Less common'.

## Bigger changes

- Take the page out of the opening steps; ask one conditional question later.
- Collect the amounts on this page and write them to the owning forms (no navigation away).
- Show carried-over amounts read-only when last year's return is in the app or was uploaded.

## Questions for the owner

- Is the goal of this page discovery (so nobody misses a carryover) or data entry? If discovery, one plain question plus situation-based rows does it with far less reading.
- May carryover amounts be entered here and stored in the owning forms' fields (two entry points, one value)?
- For users whose 2025 return is in TaxBeans, should this page disappear entirely?

## Possible defects

- Step 2 pill can never show a tick (no case in isDone) - already noted as SH-11.
- 'Reviewed' marks reset whenever the page is left, including by its own links.
- The link labels 'Other income', 'Rental income', 'Home office (actual)', 'Form 8990' do not match the sidebar labels they send the user to.
- List omits carryovers the app has screens for (Form 8859, Form 4952, Form 8396, residential energy, adoption) - a user relying on this page as the complete list would miss them.

## Suggestions for the standard

- Add a rule for signpost pages: a page that only links elsewhere is not allowed in a guided sequence; ask and store the answer in place.
- Add a rule: progress marks shown to the user must be saved with the return.
- Add to S7: a start-up step may not list situations the app cannot yet know to be possible for this person.

## Tax wording to verify

- 'More than $3,000' for the capital loss test is a simplification: the IRS test is Schedule D line 21 smaller than line 16, or Form 1040 line 15 below zero. Keep the exact test in help.
- Charitable carryovers run up to 5 years, so 'last year' wording must not exclude 2021-2024 amounts.
- NOL plain wording must not suggest a single bad year qualifies automatically; the Form 172 computation decides.
- A joint-return carryover split between spouses filing separately follows who had the loss; keep that rule reachable for married users.

## Not checked

- Spouse copy: from code, not seen.
- What each target form looks like on arrival (belongs to other batches).
- Whether the 'Back to' bar appears after following a link (from code only).
- 1366 and 1920 widths (no captures for this page).
- first_question_y_px is measured from the top of the content area (below the 57 px top bar), like data/metrics; y values quoted in findings from screenshots include the top bar.

