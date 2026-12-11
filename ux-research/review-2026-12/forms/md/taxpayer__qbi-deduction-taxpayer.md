# Qualified business income deduction

- Tab: taxpayer | Section: Deductions | Form id: `qbi-deduction-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:62 (template); help in data/qbi-deduction-help.ts`
- Spouse copy: `qbi-deduction-spouse` - Seen (screens/spouse/qbi-deduction-spouse.default.png): identical layout with 'your spouse' wording - 'No business, Schedule K-1 or Form 1099-DIV with qualified REIT dividends is entered for your spouse.' followed by the same two carryforward questions and three 'rare' boxes. Each spouse's copy lists that person's own businesses and K-1s. A spouse with nothing gets the same 1,045 px page.
- Purpose: People with their own business, a farm, a share in a partnership or S corporation, or certain real-estate fund dividends can deduct up to 20% of that income. The app works it out from what you already entered; this screen is only for the few extra figures it cannot find.
- Who needs it: Occasional: the self-employed, farmers, K-1 holders and investors with REIT dividends - and for almost all of them nothing needs to be typed here. Rare: people above the income threshold ($201,750; $403,500 joint) with K-1s that need wages and property figures, loss carryforwards from 2025 when last year's return was not done here, cooperative patrons. Everyone else (most filers) needs nothing.
- Proposed name: **Business income deduction (20%)** - Up to 20% off income from your own business, farm, partnership, S corporation or REIT dividends - worked out from what you already entered.
- Placement: stay, renamed, but list only when the person has a source; reach the K-1 detail from the K-1 statement and carryforwards from Prior-year carryovers. Merge the spouse copy into one page with a block per person on a joint return.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | First question at y 580 (below the S3 line of 500) after 9 lines of faint grey prose; full-width boxes; three always-open money boxes at 298 px; two help icons inside one sentence in the Businesses note. |
| language | 2 | 'Qualified business income', 'REIT dividend / PTP net loss', 'UBIA of qualified property', 'Specified service trade or business?', 'Aggregation group', 'Statement A (section 199A)', 'Form 8995-A Schedule D', 'on Form 1040 line 13b (line 13a before 2026)'. |
| sections | 3 | Roles are sensible (what we have / per business / carryforwards / rare) and the patron part is conditional; but the first title is wrong when empty and 'rare' is a top-level open box. |
| flow | 2 | No applicability check; carryforward questions come before anything is known to apply; the per-K-1 figures that matter only above a threshold are asked regardless. |
| speed | 3 | For most people with a business the right amount of typing is zero and the page almost achieves that - but it never says so, so the user reads three boxes to learn they can leave. |
| relevance | 2 | Everything is shown to people with no business income at all; wages / property / service-business questions are not limited to people above the threshold; carryforward questions are not limited to people without a prior return here. |
| consistency | 3 | Shared look and row cards; 'Already counted with links' is the section's best statement pattern. Section gaps 48 px, own grid class, yes/no inside a grid cell for the service-business question, free-text grouping. |

## Today

There is no 'does this apply to me' question. A filer with only a job sees a 3-line subtitle, then a box 'Already counted' that says nothing is counted ('No business, Schedule K-1 or Form 1099-DIV with qualified REIT dividends is entered for you.') plus a sentence about Forms 8995 and 8995-A, then a box 'Losses carried forward from 2025' with two yes/no, then 'Amounts not on any statement (rare)' with three open money boxes: 'Qualified business income', 'Qualified REIT dividends', 'Qualified PTP income or loss'. The first answerable question sits at y 580. With businesses or K-1s on file (from code) a 'Businesses' box adds a card per K-1 asking for 'Qualified business income', 'W-2 wages', 'UBIA of qualified property', 'Specified service trade or business?' and 'Aggregation group (optional)'. The deduction itself is never shown.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Already counted | always | 0 | A sentence listing the sources as links - a good idea - or, with none, a sentence saying there are none and where business income goes. Then a threshold note: 'At or below $201,750 of taxable income before this deduction, Form 8995 is used; above it, Form 8995-A, where W-2 wages, property and specified-service status also count.' Title contradicts the empty case. |
| Businesses | only when a business or a Schedule K-1 is on file (from code, not seen) | 5 | One card per business: for a K-1 three amounts from 'Statement A (section 199A)' and a yes/no; for every business 'Aggregation group (optional)' as free text with placeholder 'Group A'. Asked whatever the income level. |
| Losses carried forward from 2025 | always | 4 | 'Is there a qualified business net loss carried forward from 2025?' and 'Is there a REIT dividend / PTP net loss carried forward from 2025?', each opening 'Loss carried forward (enter as a positive amount)'. The closing note says they are filled from last year's return when done here - yet both questions are asked. |
| Cooperative patron (Form 8995-A Schedule D) | only with a Form 1099-PATR box 7 on file (from code, not seen) | 2 | Two amounts labelled with form lines. Correctly hidden otherwise. |
| Amounts not on any statement (rare) | always | 3 | Three open boxes the title itself calls rare; a warning appears if amounts are typed with no source on file. |

Counts: sections 3, questions default 5, questions all open 7, help icons 8, notes 4, words all open 215, height default px 1045, height expanded px 1233, first question y px 580

## Findings

- **[High / relevance / effort S]** A filer with no business, K-1 or REIT dividends gets the whole page: the app writes 'No business, Schedule K-1 or Form 1099-DIV with qualified REIT dividends is entered for you' and still asks two carryforward questions and shows three money boxes. The spouse copy repeats it.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.default.png and screens/spouse/qbi-deduction-spouse.default.png (1,045 px each); us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:84-89, :148-195
  - Recommendation: When there is no source and no carryforward on file, show one sentence - 'Nothing to do here: this deduction is for business, partnership or REIT income, and you have none on this return.' - with a single link 'I have something to add' that opens the rest. Better still, do not list the screen. (S5 S7)
- **[High / other / effort M]** The deduction is never shown. The page says 'The deduction is figured from <links>' but not what it comes to, and nothing confirms to the business owner that they are done.
  - Evidence: us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:78-83; code comment :52 ('the client-side estimate ... removed')
  - Recommendation: Result line from the calculation: 'Your business income deduction: $4,860 (20% of $24,300 from Lopez Landscaping).' plus 'Nothing else is needed from you.' when that is the case. (S13)
- **[High / relevance / effort M]** Per-K-1 figures 'W-2 wages', 'UBIA of qualified property' and 'Specified service trade or business?' and the 'Aggregation group' matter only above the income threshold (the page's own note: above it 'W-2 wages, property and specified-service status also count'). They are asked for every K-1 at every income level.
  - Evidence: us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:109-144, :335-336 (from code, not seen)
  - Recommendation: Below the threshold (taxable income from the last calculation, with a margin) ask only the K-1's business income; open the other three and the grouping only when income is above or near the threshold, saying why. (S6 S7 S26)
- **[Medium / prefill / effort L]** The Schedule K-1 figures are typed on this screen ('For each Schedule K-1 enter the figures from its Statement A (section 199A).') rather than on the K-1 statement where the paper is being copied; the help says that without them 'the amount beside the section 199A code on the K-1 is used'.
  - Evidence: us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:98-125; us-tax-ui/src/app/data/qbi-deduction-help.ts:49-53
  - Recommendation: Collect Statement A on the K-1 statement screen's surround (or straight after it); show the figures here read-only with a link. (S8 S9 S11)
- **[Medium / prefill / effort M]** Carryforwards: 'When last year's return was done here and these are blank, they are filled from its Form 8995 or 8995-A.' - yet both yes/no questions are asked of everyone and the filled value is not shown. A separate 'Prior-year carryovers' screen exists under Personal.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.expanded.png (y 586-930); us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:148-164
  - Recommendation: Show the imported amount as a tagged value ('From your 2025 return: $3,200 loss carried forward'); ask only when no prior return exists here, and in one place (Prior-year carryovers). (S8 S9)
- **[Medium / language / effort S]** Carryforward labels: 'Is there a qualified business net loss carried forward from 2025?', 'Is there a REIT dividend / PTP net loss carried forward from 2025?', 'Loss carried forward (enter as a positive amount)'.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.expanded.png (y 618-852)
  - Recommendation: 'Did your businesses have an overall loss on your 2025 return that was carried to 2026? (2025 Form 8995 line 16 or Form 8995-A line 39 - help)' and 'How much? (type it without a minus sign)'. (S14 S20)
- **[Medium / sections / effort S]** 'Amounts not on any statement (rare)' is a top-level open box with three money inputs for every visitor: 'Qualified business income', 'Qualified REIT dividends', 'Qualified PTP income or loss'.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.default.png (y 860-945)
  - Recommendation: Closed 'Less common' disclosure: 'Add business, REIT or publicly traded partnership income that is not on anything you entered (for example a corrected K-1)'. (S6 S10)
- **[Medium / layout / effort S]** Nine lines of small grey text come before the first control: a 3-line subtitle, the two-line 'No business ...' sentence and the two-line threshold sentence; the first yes/no is at y 580 at 1440x900.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.default.png; data/metrics/qbi-deduction-taxpayer.default.json first control y 580.1, noteTotalChars 810
  - Recommendation: One-sentence purpose; drop the Form 8995 / 8995-A sentence (the user cannot act on it); put the status line and the result first. (S1 S3 S21 S22)
- **[Low / language / effort S]** The subtitle exposes an internal renumbering: '... on Form 1040 line 13b (line 13a before 2026).' The first box title 'Already counted' reads oddly above 'No business ... is entered for you'.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.default.png (y 271-310, 371); us-tax-ui/src/app/data/qbi-deduction-help.ts:30-33
  - Recommendation: Remove line references from the subtitle; title the box by what it shows: 'What this is worked out from'. (S14 S20)
- **[Low / language / effort M]** 'Aggregation group (optional)' is a free-text box with placeholder 'Group A'; the Businesses note embeds two help icons mid-sentence ('... (section 199A). (i) Businesses may be combined above the threshold by giving them the same aggregation group. (i)').
  - Evidence: us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:98-103, :140-143 (from code, not seen)
  - Recommendation: Ask 'Do you run some of these businesses together as one? (only matters at higher incomes)' and let the user tick the businesses to combine; one help link after the sentence. (S14 S21)
- **[Low / consistency / effort S]** 'Specified service trade or business?' is a yes/no rendered inside a grid cell next to a text box, with no help icon; elsewhere on the page yes/no are full-width rows with an icon.
  - Evidence: us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:126-139 (from code, not seen)
  - Recommendation: Full-width question with plain wording and examples. (S17 S10)
- **[Medium / other / effort S]** Sidebar name 'Qualified business income deduction' is the statute's name; it sits 27th in the alphabetical list for all filers.
  - Evidence: screens/deductions/qbi-deduction-taxpayer.default.png (sidebar)
  - Recommendation: 'Business income deduction (20%)', listed only when a source exists. (S14 S7)

## Proposed form

1. **Where you stand** - shown when: always
   - (sources exist) read-only list: Lopez Landscaping (Business income) $24,300 - K-1 from Oak Partners $8,000 - REIT dividends $310 (Form 1099-DIV), each a link
   - (after a calculation) Your deduction: $6,522. Nothing else is needed from you.
   - (no source, no carryforward) Nothing to do here - you have no business, partnership or REIT income on this return. [I have something to add]
   - _For most visitors this is the whole page._
2. **More about your partnerships and S corporations** - shown when: a K-1 is on file AND taxable income is above or near the threshold ($201,750; $403,500 joint - from reference data)
   - Per K-1 card (titled with the entity's name): Business income for this deduction (prefilled from the K-1's code amount) ; Wages the business paid (your share) ; Original cost of its buildings and equipment (your share) ; Is it a service business (health, law, accounting ...)?
   - Do you run some of these businesses together as one? -> tick the ones to combine
   - _Below the threshold only the first figure is asked, and only when the K-1 carries no code amount._
3. **Losses from last year** - shown when: no prior-year return in the app (else shown read-only inside step 1)
   - Did your businesses show an overall loss on your 2025 return that carried over? -> amount
   - Did you have a publicly traded partnership or REIT loss carried over from 2025? -> amount
   - _Single home: Prior-year carryovers; this step links there._
4. **Less common** - shown when: closed disclosure; opens by itself for a Form 1099-PATR box 7
   - Income not on any form you entered: business income ; REIT dividends ; publicly traded partnership income or loss
   - (Form 1099-PATR box 7 on file) Cooperative payments: business income tied to those payments ; wages tied to them
   - _Sticky footer Back / Save / Save and continue._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Qualified business income deduction | Business income deduction (20%) | Recognisable; 'qualified' is the app's job. |
| Already counted | What we work this out from | Works for both the filled and the empty case. |
| At or below $201,750 of taxable income before this deduction, Form 8995 is used; above it, Form 8995-A, where W-2 wages, property and specified-service status also count. | (remove; if above the threshold: 'Because your income is over $201,750, we need three more figures for each partnership or S corporation.') | The user cannot act on form numbers. |
| Qualified business income (K-1 card) | Business income for this deduction (from the K-1's section 199A statement) | Says where to find it. |
| W-2 wages | Wages the business paid its employees (your share, from the K-1 statement) | Not the user's own W-2. |
| UBIA of qualified property | Original cost of the business's buildings and equipment (your share - 'UBIA' on the K-1 statement) | Keep the search word, explain it. |
| Specified service trade or business? | Is this a service business such as health, law, accounting, consulting, performing arts, sports or finance? (the K-1 statement says 'SSTB') | Plain with the paper's keyword. |
| Aggregation group (optional) | Combine with another of your businesses? (optional, higher incomes only) | Free-text grouping is opaque. |
| Is there a qualified business net loss carried forward from 2025? | Did your businesses show an overall loss on your 2025 return that carried over to 2026? | Plain. |
| Is there a REIT dividend / PTP net loss carried forward from 2025? | Did you have a loss from publicly traded partnerships carried over from 2025? | 'REIT dividend / PTP net loss' is form shorthand. |
| Loss carried forward (enter as a positive amount) | Amount of the loss (no minus sign) | Shorter. |
| Amounts not on any statement (rare) / Qualified PTP income or loss | Something not on any form you entered - Income or loss from publicly traded partnerships | Spell out PTP. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Up to 20% of your qualified business income - from a sole proprietorship, a farm, a partnership, an S corporation or a trust - plus 20% of qualified REIT dividends and PTP income, on Form 1040 line 13b (line 13a before 2026). It is figured for 2026 from the businesses and statements already entered; this screen adds what they don't carry. | shorten | A deduction of up to 20% of income from your own business, farm, partnership or S corporation, and of real-estate fund (REIT) dividends. We work it out from what you already entered. |
| No business, Schedule K-1 or Form 1099-DIV with qualified REIT dividends is entered for you. Business income goes on Business income (Schedule C); a Schedule K-1 or Form 1099-DIV under Statements. | shorten | Nothing to do here - you have no business, partnership or REIT income on this return. [I have something to add] |
| For each Schedule K-1 enter the figures from its Statement A (section 199A). Businesses may be combined above the threshold by giving them the same aggregation group. | shorten | Your K-1 came with a page headed 'Section 199A' (Statement A). Copy these figures from it. |
| When last year's return was done here and these are blank, they are filled from its Form 8995 or 8995-A. | merge | Show the imported amount itself: 'From your 2025 return: $3,200.' |
| A Form 1099-PATR shows qualified payments in box 7, so the deduction for the business is reduced. | keep | Keep; add the amount found. |
| Help 'Aggregation' (about 110 words citing Regulations section 1.199A-4) | shorten | What combining does, who may do it (same owners, not service businesses), one example; the regulation cite at the end. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| The whole screen body (and ideally the sidebar item, both copies) | no Schedule C / F business, no Schedule K-1, no Form 1099-DIV box 5, no safe-harbor rental, no Form 1099-PATR and no imported carryforward for this person | already computed on this screen as 'sources' / 'businesses' / 'hasPatronPayments' / 'hasSafeHarborRental' (us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:266-270, :340) |
| K-1 'W-2 wages', 'UBIA', 'service business' and 'Aggregation group' | taxable income before the deduction is clearly below the threshold | last computed return (Form 1040 line 15 before QBI) + ReferenceDataService thresholds (already loaded, us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:333-336) |
| Carryforward yes/no questions | last year's return was done in the app (value is imported) | prior-year return / carryforward bridge (the note at us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:163 says it is filled) |
| 'Amounts not on any statement (rare)' | always, until opened under 'Less common' | no fact needed |
| 'Cooperative patron' section | no Form 1099-PATR box 7 - done today | 1099-PATR statements |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Schedule K-1 section 199A figures (business income, wages, property cost, service business) | the Schedule K-1 statement (codes Z / V) holds the code amount | With the K-1 statement; shown here read-only |
| Loss carryforwards from 2025 | Prior-year carryovers (Personal); last year's return import | Prior-year carryovers |
| Is the rental a business (safe harbor) | Rental & royalty income | Rental screen (already read here) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Sources list | Business income, Farm income, K-1s, Form 1099-DIV box 5, safe-harbor rental | Already listed as links - add each amount |
| K-1 business income | K-1 section 199A code amount | Filled, editable via 'change' |
| Loss carryforwards | 2025 return's Form 8995 / 8995-A | Tagged value 'from your 2025 return' |
| The deduction | computed Form 8995 / 8995-A | Result line |

## Input speed

- Typical user: A sole proprietor with one Schedule C business below the threshold (nothing to enter) - and the far larger group of wage earners who open it by mistake.
- Today: Estimate: read about 9 lines of grey text and three boxes; 2 optional yes/no clicks about carryforwards; scroll 1.3 windows; Save. No confirmation that nothing more is needed.
- After: Estimate: read 2 lines (sources and the deduction, or 'nothing to do here'); Save and continue - 1 click.
- Biggest saving: Saying 'nothing to do here' (or the result) in the first two lines instead of showing three boxes.

## Quick wins

- Empty state: one sentence and a link instead of three boxes.
- Remove the Form 8995 / 8995-A sentence and '(line 13a before 2026)'.
- Collapse 'Amounts not on any statement (rare)'.
- Reword the two carryforward questions; show the imported amount when there is one.
- Rename 'Already counted' and the sidebar item.
- Add amounts to the list of sources.

## Bigger changes

- Result line from the calculation.
- Threshold-aware K-1 questions (ask wages / property / service only when income is high enough).
- Statement A figures collected with the K-1 statement.
- Hide the screen when no source exists.

## Questions for the owner

- May the K-1 wages / property / service-business questions be hidden when taxable income is clearly below the threshold? Example: income $90,000 - only the K-1's business income matters, so three boxes per K-1 disappear.
- May the screen be hidden (or reduced to one sentence) for people with no business, K-1 or REIT income?
- Should carryforward entry live only on Prior-year carryovers?
- May 'Aggregation group' free text become a 'combine these businesses' tick list?

## Possible defects

- Box titled 'Already counted' shows 'No business ... is entered for you' (title contradicts content) - seen.
- Subtitle exposes '(line 13a before 2026)'.
- Carryforward questions are asked although the note says the amounts are filled from last year's return; the filled values are not displayed (us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:148-164).
- Three 'rare' money boxes open by default to all filers, with a warning only after typing (us-tax-ui/src/app/forms/form-qbi-deduction.component.ts:186-194).
- First question below the first-window line (y 580).

## Suggestions for the standard

- Add an explicit empty state rule: when a form does not apply and the app knows it, the form body is one sentence plus 'I have something to add'.
- Add: questions that matter only above / below a threshold the app can evaluate are hidden on the other side of it, with a margin.
- Add: a figure copied from a statement's attachment is collected with that statement.

## Tax wording to verify

- 'Business income deduction (20%)' is shorthand: the deduction is the lesser of 20% of QBI (plus REIT / PTP) and 20% of taxable income less net capital gain, with wage / property limits and the service-business phase-out above the threshold - help must say 'up to'.
- Hiding wages / UBIA / SSTB below the threshold is safe only with a margin and a re-check at calculation, because taxable income changes as the return is completed; within the phase-in range all three are needed.
- Threshold figures on screen ($201,750; $403,500 joint; MFS differs) come from reference data - the plain text must not hard-code them.
- 'Service business' examples must match the statute's list (health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services, brokerage, and businesses whose principal asset is the reputation or skill of its employees or owners).
- Loss carryforward lines quoted in a rewrite (2025 Form 8995 line 16 / Form 8995-A line 39) are from memory of the 2025 forms - verify before use.

## Not checked

- Nothing run live. Not seen: the 'Businesses' section and K-1 cards, the sources list with links, the cooperative patron section, the manual-amount warning.
- Statement loading logic (us-tax-ui/src/app/forms/form-qbi-deduction.component.ts loadSources) was not read line by line.
- yamls/13a-qualified-business-income-taxpayer.yaml not read (note its file name still says 13a).
- Whether the K-1 statement screens can hold Statement A figures (layout frozen).

