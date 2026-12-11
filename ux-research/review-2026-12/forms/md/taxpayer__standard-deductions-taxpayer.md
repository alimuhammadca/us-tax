# Standard or itemized deductions

- Tab: taxpayer | Section: Deductions | Form id: `standard-deductions-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-standard-deductions.component.ts:72 (shell) + standard-deductions/sd-standard|sd-medical|sd-taxes|sd-interest|sd-charity|sd-casualty|sd-other|sd-paid-by|sd-territory.component.ts; help in data/standard-deductions-help.ts`
- Spouse copy: `standard-deductions-spouse` - Seen (screens/spouse/standard-deductions-spouse.default.png, 856 px): one box 'Standard deduction' with the age line and 2 yes/no ('Was your spouse blind at the end of the year?', 'Can someone else claim your spouse as a dependent?'); on separate returns 2 more ('Does your spouse itemize deductions on their separate return?', 'Did your spouse have no gross income, not file a return, and not qualify as anyone's dependent?'). No itemized parts - the subtitle sends the user to 'the Family Head's screen'. The K-1 (Form 1041) box appears on whichever copy owns the K-1. Title is '(spouse)' in lower case while the family-head copy shows the person's name. With no date of birth it shows 'No date of birth on Identification - add it so age 65 is counted.' Two questions do not justify a separate screen: they belong as a 'Your spouse' sub-group on the main form.
- Purpose: Decides how much of your income is not taxed: the fixed standard deduction everyone gets, or - if it is larger - the total of your own mortgage interest, state and property taxes, gifts to charity, big medical bills and a few rarer items.
- Who needs it: Everyone with a return (very common): every filer gets one of the two. About nine in ten filers end up with the standard deduction and need to answer almost nothing here; homeowners with a mortgage, people in high-tax states, large givers and people with big medical bills (occasional) need the itemized parts; disaster losses, Ponzi theft, repaid income, estate-tax-on-inherited-income and territory proration are rare to very rare.
- Proposed name: **Standard deduction or itemizing** - Everyone gets a fixed standard deduction. If your mortgage interest, taxes, giving and big medical bills add up to more, we use those instead - you only tell us what you had.
- Placement: stay in Deductions but move to first position (it is 32nd of 33 today), and merge the spouse copy into it as a 'Your spouse' sub-group; split nothing - the gradual reveal replaces the need for separate pages.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Full-width boxes (993 px, 1,473 px at 1920) with 304 px money boxes three to a row, stair-step rows, borderless inputs, a clipped first dropdown, the help icon up to 900 px from its question, and a non-sticky Reset / Save 6,600 px down. |
| language | 3 | Most labels are short and plain ('Repaid to you by insurance or others', 'Miles driven for medical care') - better than the rest of the section - but titles carry Schedule A line ranges, and 'Auto', 'dual-status alien', 'claim of right', 'IRD', 'Cost or other basis', 'unrelated use', '(30% limit)', 'Rev. Proc. 2009-20 safe harbor', 'Family Head' and 'figured for you' are in front of the user; help popups run well past 80 words. |
| sections | 2 | Sections follow the paper Schedule A line by line instead of what people have; every part is a box holding one yes/no plus a Clear pill; rare cases (Ponzi theft, repaid income) have top-level boxes; the first casualty item is loose while later ones are cards. |
| flow | 2 | The deciding fact (does itemizing have any chance of beating the standard deduction?) is never established, so everyone walks the whole of Schedule A; rare status questions come before common ones; amounts come before the question that decides them in several places; notes about other screens open a section. |
| speed | 2 | A standard-deduction filer meets 12 questions over 2.5 windows that cannot change the return; a homeowner retypes Form 1098 and W-2 facts the app already holds; there is no running total and no Save in view. |
| relevance | 2 | Good hiding for joint / separate / territory / K-1 cases, but the common case is not handled: itemized parts are shown to people who cannot benefit, and Ponzi theft, disaster losses and repaid income are shown to all. |
| consistency | 3 | Uses the only truly shared field components in the section (sd-yes-no, sd-amount) and the shared header and action bar, but has its own grid (.sd-row), 24 px section gaps where every sibling has 48 px, tiny radios instead of one Yes/No control, and three different looks for a repeated item. |

## Today

The form opens as a full-width white card (993 px of content at 1440, 1,473 px at 1920) with a 2-line grey subtitle and then eight bordered boxes stacked down 2.5 windows: 'Standard deduction', 'Medical and dental expenses (lines 1-4)', 'Taxes paid (lines 5-7)', 'Home mortgage interest (lines 8-10)', 'Gifts to charity (lines 11-15)', 'Casualty and theft losses (line 16)', 'Other itemized deductions (line 17)' and 'Income repaid this year (claim of right)'. The first control is a dropdown 'Deduction' whose value is cut off ('Auto - the larger of standard o...'); under it are three yes/no about blindness, being someone's dependent and being a dual-status alien; each itemized box then holds one yes/no and a 'Clear' pill. Nothing says how much the standard deduction is, what the statements already add up to, or which choice wins. Answering Yes everywhere grows the page to 6,675 px (8.3 windows) with 106 inputs laid out three to a row at 304 px each, money boxes with no visible border and no $ sign, dates as YYYY-MM-DD, and Reset / Save only at the very bottom.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Standard deduction | always | 5 | Dropdown 'Deduction' (Auto / Standard deduction / Itemize (Schedule A)), a read-only age-65 line from the date of birth, then 'Were you blind at the end of the year?', 'Can someone else claim you as a dependent?' (+ 'Is someone claiming you as a dependent on their 2026 return?' after Yes), 'Were you a dual-status alien (a resident for part of the year)?' (hidden on a joint return). The one decision that shapes the whole page is a small truncated dropdown. |
| Schedule K-1 (Form 1041) box 11 code B | only when a Schedule K-1 (Form 1041) on file has box 11 code B (from code, not seen) | 6 | Six amount boxes labelled by Schedule A line ('State and local income or sales taxes (line 5a)' ... 'Other itemized deductions (line 17)'). Good that it only appears with the statement; the title is a box reference, not a topic. |
| Medical and dental expenses (lines 1-4) | 'Did you pay medical or dental expenses in 2026?' (shown unless 'Standard deduction' is picked) | 14 | 8 boxes on Yes (seen), up to 14 with follow-ups and a repeated 'Long-term care premiums for a dependent' card. Does not say that only the part above 7.5% of income counts, so most people who answer Yes type numbers that change nothing. A good 'Medicare premiums from your statements' note appears only when a Form SSA-1099 / RRB-1099 has them. |
| Taxes paid (lines 5-7) | 'Did you pay state, local, real estate or foreign taxes in 2026?' | 21 | 10 inputs on Yes (seen), up to 21. Radio 'Deduct state and local: Income taxes / General sales taxes' with no recommendation; two date boxes ('A home sold this year - date sold', 'A home bought this year - date bought') act as hidden gates. Almost every wage earner must answer Yes because of withholding, yet the note says the withholding is 'added for you'. |
| Home mortgage interest (lines 8-10) | 'Did you pay interest or points on a mortgage on your home in 2026?' (pre-answered Yes when a Form 1098 is on file) | 23 | Opens with a note about a different screen (investment interest) and a 'This is a reverse mortgage' tick box before the amount. 6 boxes on Yes (seen), up to 23. The label 'Mortgage interest (Form 1098 box 1)' invites retyping a statement the app already has; the loan-limit and loan-use questions only appear after an amount is typed. |
| Gifts to charity (lines 11-15) | 'Did you give to charity in 2026, or have a charity carryover?' (with 'Standard deduction' picked the box becomes 'Cash gifts to charity (Form 1040 line 12f)') | 20 | 16 inputs on Yes (seen): 8 gift boxes by legal category, a 'Vehicle n' repeated card tied to Form 1098-C, and 5 carryover boxes by percentage class. The common case (cash, and bags of clothes) is not separated from the rare (conservation easement, private foundation, unrelated use). |
| Casualty and theft losses (line 16) | 'Was property of yours damaged or destroyed in a federally declared or State declared disaster in 2026?'; the sub-part 'Theft from an investment' is always open | 45 | The longest part: 2,269 px and 45 inputs when open (seen). First damaged item's fields sit loose in the box, items 2+ and 'Casualty 2' are cards. A money box 'Money stolen in an investment fraud or Ponzi scheme' is shown to every filer on first open. |
| Other itemized deductions (line 17) | 'Do you have gambling losses or other itemized deductions?' (hidden when 'Standard deduction' is picked) | 16 | Gambling losses, 'Other line 17 deductions' + 'What it is' dropdown, then two more gates for impairment-related work expenses and estate tax on inherited income ('IRD'). |
| Income repaid this year (claim of right) | 'Did you repay in 2026 more than $3,000 that you included in income in an earlier year?' - shown to everyone, whatever the deduction choice | 5 | A very rare case with its own box on every filer's page; after Yes asks the year, 'Its taxable income (Form 1040 line 15)' and 'Its filing status'. |
| Deductions tied to one kind of income (territory income excluded) | only for a bona fide resident of American Samoa or Puerto Rico who itemizes (from code, not seen) | 20 | 10 Schedule A lines x 2 boxes, no Clear button, long labels. Correctly hidden from everyone else. |
| Who paid - separate returns | only on separate returns (married filing separately, or head of household while married and living apart) when itemizing (from code, not seen) | 34 | 17 dropdowns 'Both of us / Family Head only / Spouse only' with a percent box each, listed for every category whether or not an amount was entered above. |

Counts: sections 8, questions default 12, questions all open 106, help icons 93, notes 13, words all open 1050, height default px 2036, height expanded px 6675, first question y px 340

## Findings

- **[High / relevance / effort L]** Every filer is walked through all of Schedule A. With 'Auto' (the default) the page stacks seven itemized boxes, each asking 'Did you pay ...?', although most filers take the standard deduction ($16,100 single / $32,200 joint / $24,150 head of household for 2026) and nothing they answer here can change that.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png (2,036 px, 12 questions); form-standard-deductions.component.ts:161-163 showScheduleA = election is not 'STANDARD'
  - Recommendation: Open with the answer, not the questions: show the standard deduction for this person and what the statements already add up to, then ask one question ('Did you have any of these in 2026?' with 5 tick boxes). Only ticked topics open. Keep a small 'I want to itemize anyway' link. (S5 S6 S7 S26)
- **[High / other / effort M]** Nothing on the page says what the standard deduction is, what has been counted from statements, or which way the return is going. The note says 'Auto uses whichever is larger' and 'statements already entered are counted for you' but shows no number. (The code comment says an earlier live preview was removed because it disagreed with the calculation.)
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png; data/standard-deductions-help.ts:35-36; form-standard-deductions.component.ts:52-53
  - Recommendation: Show a result band at the top fed by the last calculation, not by a second formula in the page: 'Standard deduction: $16,100. Itemized so far: $9,240. We will use the standard deduction.' with 'as of the last calculation' and a refresh on Save. (S13 S24)
- **[High / layout / effort S]** The one decision that shapes the whole page is a 304 px dropdown labelled 'Deduction' whose chosen text is cut off: 'Auto - the larger of standard o...'. It is also cut at 1366.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png t0 (y 400-438); data/metrics/standard-deductions-taxpayer.default.json layoutIssues.truncatedSamples
  - Recommendation: Replace with three visible choices, default pre-chosen and explained: 'Let TaxBeans pick the larger (recommended)', 'Use the standard deduction', 'Itemize even if it is smaller'. Move it under an 'Options' disclosure once the result band exists. (S6 S15 S17)
- **[Medium / layout / effort M]** Content is as wide as the window allows: 993 px at 1440 and 1,473 px at 1920; money boxes are 304 px (464 px at 1920) for a 6-digit amount, three to a row, so a row with one follow-up leaves two thirds of the width empty ('Long-term care insurance premiums - for you', 'Lodging away from home for medical care', 'A home sold this year - date sold').
  - Evidence: metrics expanded.json formView.w 993, expanded.w1920 1473, controlWidths 304 x51; screens/deductions/standard-deductions-taxpayer.expanded.png t0-t2
  - Recommendation: Use the standard reading column (about 800 px) and fixed widths by content (money 160, date 160, percent 96). Put one question per line except natural pairs (amount + 'repaid'), so the eye runs straight down. (S2 S15)
- **[High / layout / effort M]** Text and money boxes have no visible edge - a pale grey fill on white with a grey '0.00' - while dropdowns and the date button have a 1 px border. An empty box looks disabled, and '0.00' reads as an entered value.
  - Evidence: screens/deductions/standard-deductions-taxpayer.expanded.png t0-t5 (every amount box); findings/visual_deductions.md VD-12
  - Recommendation: One input kit: 1 px border, white fill, 40 px high, $ prefix and right-aligned digits for money; no '0.00' placeholder. (S15 S16)
- **[Medium / layout / effort S]** Help icons on yes/no questions sit at the far right edge of the box (x 1336) while the question ends around x 640-1040 - up to 700 px away (more at 1920). On amount boxes the icon is at the end of the 304 px column, so the two placements differ on the same screen. 93 help icons are visible when everything is open.
  - Evidence: metrics expanded.json help.iconCount 93; screens/deductions/standard-deductions-taxpayer.expanded.png t0 ('Were you blind at the end of the year?' icon at x 1336)
  - Recommendation: Put the icon directly after the label text. Cut icons to the questions that need one: a help icon on every box, many opening the same text, trains people to ignore them. (S14 S21)
- **[High / layout / effort M]** Reset and Save sit only at the bottom of the page - 6,600 px down when parts are open - and Save is a pale tint (light blue with blue text) that reads as secondary next to the white outlined Reset. There is no 'Save and continue' and no sign of where you are in the page.
  - Evidence: metrics expanded.json actionsBar position 'static', y 6580; screens/deductions/standard-deductions-taxpayer.expanded.png t5
  - Recommendation: Sticky footer with Back / Save / Save and continue, Save as the solid primary button; move Reset into a quiet 'More' menu. Add a small section list ('Medical - Taxes - Home loan - Giving - Other') that shows which parts are open and have amounts. (S4 S24)
- **[Medium / sections / effort S]** Section titles are Schedule A line ranges: 'Medical and dental expenses (lines 1-4)', 'Taxes paid (lines 5-7)', 'Home mortgage interest (lines 8-10)', 'Gifts to charity (lines 11-15)', 'Casualty and theft losses (line 16)', 'Other itemized deductions (line 17)', 'Cash gifts to charity (Form 1040 line 12f)', 'Schedule K-1 (Form 1041) box 11 code B'.
  - Evidence: us-tax-ui/src/app/forms/standard-deductions/sd-medical.component.ts:24, sd-taxes.component.ts:53, sd-interest.component.ts:31, sd-charity.component.ts:33/51, sd-casualty.component.ts:28, sd-other.component.ts:27, sd-standard.component.ts:70
  - Recommendation: Name sections by what the person has: 'Medical bills', 'State, local and property taxes', 'Home loan interest', 'Gifts to charity', 'Disaster losses', 'Other deductions'. Keep the line reference in help only. (S14 S20)
- **[Medium / sections / effort M]** Each part is a bordered box whose default content is one yes/no and a 'Clear' pill - seven such boxes in a row, 162 px each, with 24 px between. The Clear pill is offered before anything has been entered.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png t0-t1; metrics default.json sections[1..7] h about 138-162
  - Recommendation: Replace the seven boxes with one check-list question; show a section card only once its topic is ticked; show Clear only when the section holds data. (S10 S6)
- **[High / sections / effort M]** Rare cases get top-level boxes on everyone's page: 'Income repaid this year (claim of right)' is its own box for all filers, and inside 'Casualty and theft losses' the sub-part 'Theft from an investment' shows an open money box 'Money stolen in an investment fraud or Ponzi scheme' to every filer on first open.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png t1; sd-casualty.component.ts:136-139 (outside the hasCasualtyLoss gate); sd-other.component.ts:80-124
  - Recommendation: Move both, with disaster losses, impairment-related work expenses, estate tax on inherited income, the K-1 excess deductions and bond premium items, behind one closed 'Less common situations' list at the end, each a single tick box. (S6 S7 S11)
- **[Medium / flow / effort S]** Order follows the tax form, not likelihood: the status questions put blindness and 'dual-status alien' ahead of anything common; within Home mortgage interest the first things are a note about another screen ('Interest on money borrowed to invest goes on Investment interest expense (Form 4952).') and a tick box 'This is a reverse mortgage', before the interest amount.
  - Evidence: screens/deductions/standard-deductions-taxpayer.expanded.png t1 (y 696-880); sd-interest.component.ts:34-47
  - Recommendation: Common first: amount of interest, then 'anything unusual about this loan?' (over the limit, part used for something else, reverse mortgage, seller-financed, points) as a closed list. Move the investment-interest pointer to the end of the section. (S11)
- **[Medium / flow / effort M]** Several boxes appear before the yes/no that controls them, or use an input as a hidden gate: 'Your cost of that property' (private foundation gift) sits in the row above 'Is it qualified appreciated stock (publicly traded)?' which decides whether it shows; 'A home sold this year - date sold' and 'A home bought this year - date bought' are date boxes labelled as statements that open a second box once filled; typing 'Lodging' opens 'Nights' and 'Who stayed' beside it.
  - Evidence: sd-charity.component.ts:75-81; sd-taxes.component.ts:140-147; sd-medical.component.ts:78-88
  - Recommendation: Ask the yes/no first ('Did you sell a home in 2026?'), then reveal the date and amount underneath it; never reveal a field to the left of or above the control that opened it. (S11 S6)
- **[High / prefill / effort M]** The home loan part asks the user to type 'Mortgage interest (Form 1098 box 1)' and 'Points paid (Form 1098 box 6)' although the app holds the Form 1098 and (per the backend) fills both when the boxes are left blank - the screen never says so, and gives no hint whether a typed figure replaces or adds to the statement. Compare the taxes part, which says 'State and local income tax withheld on your Forms W-2, W-2G and 1099 is added for you.'
  - Evidence: sd-interest.component.ts:48, :98, :158-162; us-tax-be Form1098RentalLink.java:140-168 ('a typed amount wins'); screens/deductions/standard-deductions-taxpayer.expanded.png t1
  - Recommendation: Show the statement figures as read-only lines with a link ('From your Form 1098, Wells Fargo: interest $8,420, points $0 - change on the statement') and one optional box 'Other home loan interest not on a Form 1098'. (S9 S26)
- **[High / defect / effort M]** Follow-up questions in the home loan part depend on a typed amount, not on the statement: 'Were your home loans more than $750,000 ...?', 'Was all of the home loan used to buy, build or improve the home?' and 'How were the points paid?' only show when the typed interest / points box is above zero. A user who (correctly) leaves the boxes blank because the Form 1098 is on file never sees them. To verify against the calculation; a note for a box 2 over the limit exists only after a 'No'.
  - Evidence: sd-interest.component.ts:49-56 (*ngIf homeMortgageInterestPaid > 0), :101, :137-141 box2OverLimitAfterNo; form-standard-deductions.component.ts:228 (gate opened by a Form 1098)
  - Recommendation: Key the follow-ups on 'interest from statements + typed interest > 0', and pre-answer the limit question from Form 1098 box 2 when all loans are on file ('Your loans total $412,000 - under the $750,000 limit'). (S5 S9)
- **[Medium / prefill / effort L]** Facts already on file are asked again or typed again: real estate tax (Form 1098 box 10 is on the statement; help text even says to copy it from there), state estimated payments and last year's state balance (last year's return when done here), gambling losses (Forms W-2G on file show the winnings that cap them), the prior-year taxable income and filing status for repaid income (Last year 1040 upload), medical insurance paid as self-employed (Self-employed health insurance screen).
  - Evidence: data/standard-deductions-help.ts (realEstateTaxesPaid: 'from Form 1098 ... box 10'); sd-other.component.ts:116-120; sd-taxes.component.ts:76-78
  - Recommendation: For each, show what the app has ('Form 1098 box 10 shows $3,900 of property tax - use it?') and let the user confirm with one click. (S8 S9 S26)
- **[High / relevance / effort S]** The medical part does not say that only the amount above 7.5% of income counts, so anyone who paid any medical bill answers Yes and types up to 14 figures that, for most, deduct nothing. The app knows the income from the last calculation.
  - Evidence: us-tax-ui/src/app/forms/standard-deductions/sd-medical.component.ts:27; help 'hasMedicalExpenses' mentions 7.5% only inside the popup
  - Recommendation: Put the threshold in the question: 'Did you pay more than about $4,900 of medical and dental bills yourself in 2026? (Only the part above 7.5% of your income counts.)' with the figure worked out from the return; fall back to the plain rule when income is not known yet. (S5 S21)
- **[Medium / relevance / effort M]** 'Were you a dual-status alien (a resident for part of the year)?' is asked of every unmarried or separately-filing person, third on the page; 'This is a reverse mortgage' is offered to every homeowner (reverse mortgages are for people 62 or older, and the app has the date of birth); five carryover boxes for charity show to everyone who gave anything.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png t0 (y 613); sd-standard.component.ts:51; sd-interest.component.ts:40-46; sd-charity.component.ts:106-119
  - Recommendation: Move the dual-status question to where citizenship / residency is asked (Filing status or Identification) or into 'Less common'; show the reverse mortgage choice only at 62+; show the carryover block only when last year's return (done here) has one or the user ticks 'I have unused gifts from earlier years'. (S7 S8)
- **[Medium / language / effort M]** Tax-preparer words in labels: 'Auto', 'dual-status alien', 'Cost or other basis', 'Property put to an unrelated use (value)', 'Cash gifts to a private foundation (30% limit)', 'Cash to public charities (60%)', 'Conservation easement (appraised value)', 'IRD', 'claim of right', 'A Ponzi-type scheme using the Rev. Proc. 2009-20 safe harbor?', 'Other line 17 deductions', 'impairment-related work expenses', 'Part of box 5 paid ahead for later years', 'Deduct this territory income tax on Schedule A instead of claiming it as a credit (Form 5074, 8689 or 1116)?'.
  - Evidence: sd-charity.component.ts:58-116; sd-casualty.component.ts:38, :152; sd-other.component.ts:31-70; sd-interest.component.ts:95; sd-taxes.component.ts:85
  - Recommendation: Rewrite as in label_rewrites; a percentage class or form number never belongs in a label. (S14 S20)
- **[Medium / language / effort S]** Words the standard rules out appear in user text: 'Family Head' (radio 'Whose income was repaid? Family Head / Spouse', the 'Who paid' dropdowns 'Family Head only', spouse subtitle 'on the Family Head's screen'), 'figured for you' / 'Figure the sales tax from', and leftover notes for developers: 'Donated vehicle (an older entry - better listed above)', 'Carryover total (an older entry - counted as cash)', 'Your share, if already figured (an older entry)', and in help 'the return uses 21 cents a mile, the 2025 rate, until the IRS rate for 2026 medical driving is confirmed'.
  - Evidence: sd-other.component.ts:99-104, :75; sd-paid-by.component.ts:66,78; sd-charity.component.ts:103,121; data/standard-deductions-help.ts (medicalMilesDriven)
  - Recommendation: Use the people's names ('Ali' / 'Sara'), 'worked out for you', and drop or reword the legacy boxes ('An amount saved earlier - move it to the list above'). (S20)
- **[Medium / language / effort M]** Notes are faint and some are long: the reverse mortgage note is 3 lines / 60 words at full width in light grey; the Form 1098 box 2 note is 50 words citing 'Pub. 936, Part II'; the subtitle is 2 lines. Help popups are much longer than the 80-word target (several over 120 words, e.g. territory income tax, average mortgage balance, shares of the premiums).
  - Evidence: screens/deductions/standard-deductions-taxpayer.expanded.png t1 (y 838-888); sd-interest.component.ts:60-65, :164-167; data/standard-deductions-help.ts; findings/visual_deductions.md VD-4 (2.56:1)
  - Recommendation: Two lines at most beside the field, dark enough to read (4.5:1); the rest in help written as: what it is, where to find it, what if you don't have it, one example. (S21 S22)
- **[Medium / consistency / effort M]** Three different looks for a repeated thing on one screen: long-term care premiums for a dependent and donated vehicles are small cards titled 'Vehicle 1'; the first damaged item of a casualty is loose fields in the section while 'Item 2' and 'Casualty 2' are cards (numbering starts at 2); the 'Who paid' list is 17 dropdowns in a grid. 'Add ...' buttons float below, outside the card they add to.
  - Evidence: screens/deductions/standard-deductions-taxpayer.expanded.png t2-t4; sd-casualty.component.ts:38-135
  - Recommendation: One repeated-item pattern: titled card ('Damaged item 1 - Roof'), collapsed summary line when not being edited, Add at the bottom, Remove with confirmation. (S12)
- **[Low / consistency / effort S]** Section gap is 24 px here and 48 px on the other seven screens of this batch; yes/no is a pair of 20 px radios; the age line, the K-1 note and the Medicare note use three different note styles (.section-instructions, .section-instructions.warn in amber, .info-note).
  - Evidence: metrics default.json sectionGaps 24 vs additional-deductions 48; sd-fields.ts:36-48; sd-medical.component.ts:29
  - Recommendation: Adopt the spacing scale and the single Yes/No control from the standard; one note style and one warning style. (S17 S19)
- **[Medium / validation / effort M]** No field shows an error on leaving it and nothing is marked required or optional (one box says '(optional)': 'Value just before (optional)'). Missing answers appear only after Save as one sentence in a banner at the top of a page that may be 8 windows long: 'Saved. Still to answer: how the points were paid; the mortgage balance on December 31 (or the average balance); ...' with no links to the boxes.
  - Evidence: form-standard-deductions.component.ts:486-516, :541; metrics requiredControls 0
  - Recommendation: After Save list what is still needed as links that jump to and focus the box, and mark the same boxes in place. (S18 S23 S24)
- **[Low / validation / effort S]** Pressing Enter in any box submits the form (the code comment says so), and the dual-status warning 'A dual-status alien can't take the standard deduction - Schedule A is used.' appears while the dropdown above still reads 'Auto - the larger of standard o...' - the page gives two messages.
  - Evidence: form-standard-deductions.component.ts:535 ('A submit (Enter in a box, Save)'); screens/deductions/standard-deductions-taxpayer.expanded.png t0 (y 766)
  - Recommendation: Enter moves to the next field; when a rule forces itemizing, lock the choice visibly ('You must itemize because ...') instead of leaving 'Auto' selected. (S25)
- **[Medium / accessibility / effort M]** From code, not tested live: help icons are <i role=button tabindex=0> with only a click handler, so they take focus but Enter / Space do nothing; each yes/no label points (for=) at a div, and the radiogroup has no accessible name; 'Seller's SSN or EIN', 'Dependent', 'Who stayed', 'Its filing status', 'Form 1098-C' have no help although their neighbours do; label text is 12.8 px.
  - Evidence: sd-fields.ts:58-62; sd-interest.component.ts:85-88; metrics labelFontSizes 12.8 x105
  - Recommendation: Make help a real button, name each radiogroup by its question (aria-labelledby), raise labels to 14 px. (S22 S25)
- **[Medium / other / effort M]** 'Reset' wipes the whole screen and saves the blank at once; each section 'Clear' and row 'Remove' confirm with 'cannot be undone'. Four destructive controls (Reset, section Clear, row Clear on siblings, Remove) sit close together and none can be undone.
  - Evidence: form-standard-deductions.component.ts:524-531 (reset then saveForLink); sd-fields.ts:41
  - Recommendation: Keep Remove on repeated items; drop per-section Clear in favour of unticking the topic (with a confirm that names what is lost); offer Undo for a few seconds after any of them. (S24)
- **[Medium / sections / effort M]** 'Who paid - separate returns' lists all 17 categories ('Foreign taxes', 'Estate tax on income in respect of a decedent', 'Theft from an investment' ...) whether or not an amount was entered, each with a dropdown whose placeholder is the default ('Both of us (50/50)'). From code, not seen.
  - Evidence: sd-paid-by.component.ts:8-27, :47-56
  - Recommendation: Ask 'who paid' right under each amount that was entered ('Paid by: both / Ali / Sara'), only on separate returns; delete the summary section. (S6 S7 S11)
- **[Medium / other / effort L]** The same deductions are entered on two screens: gifts of property and donated vehicles here and on Noncash charity (Form 8283); foreign income taxes here and the Foreign tax credit screen (a warning appears only after both are filled); home mortgage interest here, on Mortgage interest credit and on Home office.
  - Evidence: findings/deductions.md DE-11; sd-taxes.component.ts:136-138; sd-charity.component.ts:66-104
  - Recommendation: One owner per fact; the other screen shows the figure with a link. For gifts of property: enter each gift once on the gift list and let this screen show the total. (S8)
- **[High / other / effort S]** Sidebar: the form everyone needs is the 32nd of 33 items in an alphabetical Deductions list, under 'Small employer retirement plan credits (Form 8881)' and above 'Suspended passive losses (Form 8582)'.
  - Evidence: screens/deductions/standard-deductions-taxpayer.default.png t0 (sidebar); findings/deductions.md DE-1
  - Recommendation: List it first in Deductions, before any credit. (S11)

## Proposed form

1. **Where you stand (result band, no questions)** - shown when: always, at the top; refreshed from the last calculation on open and after Save
   - (read-only) Your standard deduction: $16,100 - single, under 65 (from Filing status and your date of birth - change)
   - (read-only) Already counted from your statements: state income tax withheld $3,210 (2 Forms W-2); home loan interest $8,420 (Form 1098); property tax $3,900 (Form 1098 box 10); Medicare premiums $2,100 (Form SSA-1099) - each with a link
   - (read-only) Right now we would use: the standard deduction (your own deductions so far: $15,530)
   - _Replaces the subtitle, the age line and the 'Auto' dropdown. If no calculation has run yet, show the standard amount only. When the gap is large ('you would need $9,000 more to benefit'), say so - it tells most people they are done._
2. **A few facts about you** - shown when: always; one line each, only the ones not known elsewhere
   - Were you legally blind at the end of 2026? (Yes / No)
   - Could someone else claim you as a dependent for 2026 - even if they don't? (Yes / No) -> if Yes: Is someone actually claiming you on their 2026 return?
   - Your spouse (joint return or spouse on file): the same two questions for your spouse, on this page
   - _Spouse copy merges here as a sub-group 'Your spouse' (S8). 'Could someone claim you' is read by four other screens - consider moving it to Filing status (owner question). Dual-status moves to step 9._
3. **Anything to add?** - shown when: always; the single applicability question
   - Did you have any of these in 2026? Tick all that apply: [ ] A home loan (mortgage)  [ ] State, local or property taxes not shown above  [ ] Gifts to charity  [ ] Large medical or dental bills (more than about $X - 7.5% of your income)  [ ] Something less common (disaster loss, gambling losses, money you had to pay back ...)  [ ] None of these
   - _Topics with a statement on file arrive ticked ('We ticked Home loan because you entered a Form 1098'). 'None of these' on a standard-deduction return ends the form: 'You're done - we will use the standard deduction of $16,100.' Standard-deduction filers who gave cash still see step 6 short form (up to $1,000 / $2,000 counts without itemizing)._
4. **Home loan interest** - shown when: 'A home loan' ticked or a Form 1098 on file
   - (read-only) From your Form 1098(s): lender, interest, points, amount owed on January 1 - change on the statement
   - Home loan interest not on a Form 1098 you entered ($, optional)
   - Did you owe more than $750,000 in total on your home loans at any time in 2026? (pre-answered 'No - you owed $412,000' when box 2 of every loan is known) -> Yes: amount owed on December 31; date the loan was taken out; part owed on loans from before December 16, 2017
   - Was the whole loan used to buy, build or improve the home? -> No: what share was used for something else (%)
   - Anything else about this loan? (closed list) [ ] I paid points -> how (buying my main home / refinance or other) -> loan length in months  [ ] I paid the seller, not a bank -> interest, seller's name, SSN or EIN, address  [ ] Mortgage insurance premiums not on a Form 1098  [ ] It is a reverse mortgage (shown only at age 62 or older)  [ ] Leftover points from a loan that ended this year
   - _On separate returns each amount gets 'Paid by: both / <name> / <name>' directly under it._
5. **State, local and property taxes** - shown when: 'taxes' ticked
   - (read-only) Already counted: state and local income tax withheld (from Forms W-2 / 1099) and property tax on Form 1098 box 10
   - Which do you want to deduct - state income tax (usually larger) or sales tax? (pre-chosen: income tax; in a state with no income tax: sales tax)
   - State estimated tax payments you made in 2026 ($)
   - State tax you paid in 2026 for an earlier year (for example the balance with last year's state return) ($)
   - Property tax you paid yourself, not through your lender ($)
   - Car or other personal property tax based on value ($)
   - Did you buy or sell a home in 2026? -> date and the full year's property tax bill for each
   - Less common: foreign income tax you want to deduct instead of taking the credit; other state or local income tax; sales-tax details (lived in <state> all year? local rate; big purchases); territory income tax
   - _Show the running line 'Taxes counted: $9,810 of the $40,400 limit' (limit from reference data)._
6. **Gifts to charity** - shown when: 'Gifts to charity' ticked; on a standard-deduction return only the first two questions
   - Money you gave to charities in 2026 (cash, check, card) ($)
   - Value of anything you got back for those gifts (a dinner, tickets) ($)
   - Clothes, furniture and other things you gave - what they were worth ($) (over $500: we will ask for the details on the gift list)
   - Did you give a car, boat or plane? -> one card per vehicle: pick its Form 1098-C; what it was worth
   - Less common (closed): shares or property that had gone up in value; gifts to a private foundation or donor-advised fund; conservation easement; unused gifts from earlier years (shown filled when last year's return was done here)
   - _Running line: 'Gifts counted: $2,350'. The gift list for property is the Noncash charity (Form 8283) screen - link, don't re-ask._
7. **Medical and dental bills** - shown when: 'Large medical bills' ticked
   - (read-only) Only the part above $X (7.5% of your income) counts. Already counted: Medicare premiums $2,100 (Form SSA-1099)
   - Medical and dental bills you paid yourself in 2026 ($) - help lists what counts
   - How much of that did insurance or anyone else pay back? ($) -> if more than zero: did your employer pay for that insurance? (all / part / none) -> part: both premium amounts
   - Miles you drove for medical care
   - Less common (closed): long-term care insurance premiums (you / spouse / each dependent by name); overnight stays for care (cost, nights, who stayed); changes to your home for medical reasons (cost, added value); ramps and other changes for a disability
   - _Running line: 'Counts toward your deductions: $0 so far (you need more than $X)'._
8. **Less common situations** - shown when: 'Something less common' ticked; a closed list, each line a tick box that opens its own short block
   - [ ] My property was damaged in a declared disaster -> one card per event: what happened, federal or state declaration, FEMA number, dates; then one card per damaged item (what it is, what you paid for it, drop in value or repair cost, insurance received and still expected, date bought)
   - [ ] I lost money in an investment fraud or Ponzi scheme -> amount, who ran it, expected recovery, safe-harbor questions in plain words
   - [ ] Gambling losses -> amount (winnings on file from Forms W-2G shown)
   - [ ] I had to pay back more than $3,000 I was paid in an earlier year -> amount, year, (prefilled) that year's taxable income and filing status, whose income (joint return)
   - [ ] Work expenses I need because of a disability -> amounts
   - [ ] Income I received from someone who died, where their estate paid estate tax -> three amounts
   - [ ] Bond premium, loss on certain debt, or unrecovered pension cost -> amount and which
   - (appears by itself, pre-ticked) Deductions passed to me by an estate or trust that closed - when a Schedule K-1 (Form 1041) shows box 11 code B
   - (appears by itself) Splitting deductions between U.S. and Puerto Rico / American Samoa income - for a territory resident who itemizes
   - _Everything in this step is hidden from the ordinary filer today's page shows it to. Item 1 becomes a card like the others (today it is loose fields)._
9. **Options** - shown when: closed disclosure at the very end
   - How should we choose? Use whichever is larger (recommended) / Always use the standard deduction / Itemize even if it is smaller
   - Were you a U.S. resident for only part of 2026? (if not asked on Filing status)
   - Separate returns only: Does your spouse itemize on their own return? (then you must too)
   - _When a rule forces itemizing, the first line is locked with the reason. Sticky footer throughout: Back / Save / Save and continue; after Save: 'Saved. Still needed: ...' as links._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Deduction: Auto - the larger of standard or itemized / Standard deduction / Itemize (Schedule A) | How should we choose? Use whichever is larger (recommended) / Always use the standard deduction / Itemize even if it is smaller | 'Auto' and 'Schedule A' mean nothing to a non-expert; the text is cut off today. |
| Can someone else claim you as a dependent? | Could a parent or someone else claim you as their dependent for 2026 - even if they don't? | People confuse 'can' with 'does'; the second question then asks 'does'. |
| Were you a dual-status alien (a resident for part of the year)? | Did you move to or leave the United States in 2026 and count as a U.S. resident for only part of the year? | 'Dual-status alien' is IRS language; describe the situation. |
| Deduct state and local: Income taxes / General sales taxes | Which do you want to deduct? State and local income tax (usually larger) / Sales tax (choose this if your state has no income tax) | A choice with no guidance; the help already says which is usually larger. |
| Other state or local income taxes | State or local income tax you paid that is not on a W-2 or 1099 and not listed above | 'Other' only makes sense once the user knows withholding is already counted. |
| Real estate taxes (not a home sold or bought this year) | Property tax you paid on your home and land in 2026 | The exclusion in brackets belongs in the reveal ('Did you buy or sell a home this year?'). |
| Mortgage interest (Form 1098 box 1) | Home loan interest not on a Form 1098 you entered | The statement is already counted; the label invites double entry. |
| Were your home loans more than $750,000 ($1,000,000 for loans before December 16, 2017) at any point in 2026? | Did you owe more than $750,000 in total on your home loans at any time in 2026? | Ask the simple test first; ask about loans from before December 16, 2017 only after a Yes. |
| Average balance for the year (blank: averaged with Form 1098 box 2) | Average amount you owed during 2026 (leave empty and we will work it out) | A rule inside brackets inside a label. |
| Cash gifts to a private foundation (30% limit) | Money given to a private foundation (for example a family foundation) | The limit is the app's job; say what the thing is. |
| Property put to an unrelated use (value) | Things you gave that the charity will sell or not use for its own work - what they were worth | 'Unrelated use' is a legal term. |
| Cost or other basis | What you paid for it (plus improvements) | 'Basis' is jargon; used 3 times in the disaster part. |
| Was property of yours damaged or destroyed in a federally declared or State declared disaster in 2026? | Was your home, car or other property damaged or destroyed in 2026 by a disaster that the President or your state's governor declared? | 102 characters of legal adjectives today - the longest label on the screen. |
| Did you report income of someone who died (IRD) on which federal estate tax was paid? | Did you receive income that belonged to someone who died (for example their retirement account), and did their estate pay federal estate tax on it? | 'IRD' is unknown to ordinary filers. |
| Did you repay in 2026 more than $3,000 that you included in income in an earlier year? (section title: Income repaid this year (claim of right)) | Did you have to pay back more than $3,000 in 2026 that you were paid, and paid tax on, in an earlier year? (title: Money you had to pay back) | 'Claim of right' is a legal doctrine name. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| The standard deduction or Schedule A (Itemized Deductions) for 2026. Auto uses whichever is larger; enter the itemized amounts you have - statements already entered are counted for you. | shorten | Everyone gets a fixed standard deduction. If your own deductions add up to more, we use those instead - you don't have to choose. |
| You are under 65 at the end of 2026 (from the date of birth). | merge | Fold into the result band: 'Standard deduction for a single person under 65: $16,100.' Show the age only when it changes the amount ('65 or older adds $2,050'). |
| The dependent worksheet uses your earned income from the return - figured for you. | shorten | Because someone can claim you, your standard deduction depends on what you earned. We work it out from your income. |
| A dual-status alien can't take the standard deduction - Schedule A is used. | shorten | People who were U.S. residents for only part of the year can't use the standard deduction, so we will itemize for you. |
| State and local income tax withheld on your Forms W-2, W-2G and 1099 is added for you. | keep | Keep, but with the number and a link: 'Already counted from your statements: $3,210 of state income tax (2 Forms W-2).' |
| Interest on money borrowed to invest goes on Investment interest expense (Form 4952). | move to help | Move to the end of the home loan section as a link: 'Borrowed money to invest instead? Enter that under Investment interest.' |
| Interest on a reverse mortgage is usually added to the loan balance instead of being paid. It can be deducted only in the year it is actually paid - usually when the loan is paid off. Enter only the interest you paid in 2026; if you ... | shorten | With a reverse mortgage, enter only interest you actually paid in 2026 - not interest added to what you owe. Example and details in help. |
| Your Form 1098 box 2 shows more than $750,000 of mortgage principal. Only the average balance for the year decides whether part of the interest is not deductible (Pub. 936, Part II): enter the December 31 balance (it is averaged with box 2) or the average. | shorten | Your Form 1098 shows you owed more than $750,000 at the start of the year, so part of the interest may not count. Enter what you owed on December 31. |
| Donated vehicles, boats and airplanes - one row each with its Form 1098-C. | shorten | Gave away a car, boat or plane? Add it here and pick the Form 1098-C the charity sent you. |
| Carryover of gifts over the limits in earlier years - brought in for you from last year's return done here; type it only otherwise. | shorten | Gifts from earlier years that were over the limit: we bring these in from last year's return. Enter them only if last year's return was not done here. |
| A qualified disaster loss: $500 is subtracted, with no 10% of income reduction. | move to help | (help) For this kind of disaster the first $500 of each loss doesn't count, and there is no further reduction. |
| Other items damaged in this same casualty (each limited on its own; the $100 or $500 applies once). | shorten | Was anything else damaged in the same event? Add each item. |
| Each item goes on the return of the spouse who paid it. When you both paid, enter the part the Family Head paid as a percent; left blank, it is split 50/50. | shorten | You are filing separate returns, so tell us who paid each amount. If you both paid, we split it in half unless you give another share. |
| Help: 'Miles in your own car to get medical care (the return uses 21 cents a mile, the 2025 rate, until the IRS rate for 2026 medical driving is confirmed) ...' | shorten | Miles you drove to get medical care. We multiply them by the IRS rate. Add parking and tolls to your medical bills instead. |
| Help 'Territory income tax' (about 150 words), 'Average mortgage balance' (about 110), 'Shares of the premiums' (about 100) | shorten | Rewrite each to under 80 words in the order: what it is - where to find it - what if you don't have it - one example. |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| All itemized sections (medical, taxes, home loan, giving, other) | the person ticks 'None of these' and no statement on file feeds an itemized line; or the last calculation shows itemized so far far below the standard deduction and nothing is ticked | TaxReturnService (last computed Schedule A lines and Form 1040 line 12e); filing status from the filing-status form; statements list (Forms 1098, W-2 box 17, SSA-1099) |
| 'Were you a dual-status alien ...?' | always on a joint return (done today); otherwise move to Filing status / Identification and show here only when that answer says part-year resident | filing-status form (owns the married / lived-apart / nonresident facts); today sd-standard.component.ts:51 hides it only for joint returns |
| 'This is a reverse mortgage' tick box | the borrower (and spouse) are under 62 at the end of the year | identification-taxpayer dateOfBirth / identification-spouse spouseDateOfBirth - already read on this screen for age 65 |
| 'Theft from an investment' money box | always, until the person ticks it in 'Less common situations' | no fact needed - it is open to everyone today (sd-casualty.component.ts:136) |
| 'Income repaid this year (claim of right)' section | always, until ticked in 'Less common situations' | no fact needed |
| Casualty / disaster section | always, until ticked in 'Less common situations' | no fact needed; a Form 1099 or FEMA data is not on file |
| Charity carryover boxes (5 by percentage class + year) | last year's return was done here and carried nothing forward; or the user has not ticked 'unused gifts from earlier years' | prior-year carryovers / the Schedule A charitable carryforward bridge (importedPriorYear... in the backend); 'Prior-year carryovers' screen |
| Sales-tax detail (lived in state all year, local rate, area list, big purchases) | the person keeps the default 'state income tax'; pre-choose sales tax only for residents of states with no income tax | address-taxpayer state (already read as residenceState) |
| Mortgage loan-limit follow-ups (December 31 balance, average, pre-2017 part, binding contract) | Form 1098 box 2 of every loan on file totals under the limit ($750,000 / $375,000 separate) and the person adds no other loan | Form 1098 statements - box 2 already summed in form-standard-deductions.component.ts:230 |
| 'Whose income was repaid?' and every 'Paid by' choice | not a joint return (first) / not separate returns (second) - done today; additionally hide 'Paid by' for categories with no amount | filing-status form; the amounts on this screen |
| Long-term care premiums 'for your spouse' / 'for a dependent' | no spouse / no dependents - done today | filing-status; dependents list |
| 'Other itemized deductions' and the full charity list | 'Always use the standard deduction' is chosen - done today (only cash gifts stay) | deductionElection on this screen |
| Medical section | the amount typed plus statement premiums cannot pass 7.5% of income: keep it open but say plainly 'this will not change your tax' instead of asking for the 13 follow-ups | AGI from the last calculation (Form 1040 line 11) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Can someone else claim you (your spouse) as a dependent? Is someone claiming you? | Read from this form by Education credits, Earned income credit, Retirement savings credit and Clean vehicle credit (grep someoneCanClaimYou); it is a Form 1040 header checkbox | Filing status (asked once for each spouse); this form shows it read-only with a link |
| Blind at the end of the year (you / spouse) | Not asked on another screen (searched the forms folder) - but it is a Form 1040 header checkbox next to the age box, and age already comes from Identification | Identification, next to the date of birth; shown here read-only |
| Gifts of property and donated vehicles (amounts) | Noncash charity (Form 8283) - each gift again, with a warning when the two disagree | Noncash charity as the single gift list; this form shows the total |
| Foreign income taxes paid | Foreign tax credit (Form 1116) screen; statements (Form 1099-DIV / 1099-INT foreign tax boxes) | Foreign tax credit screen, with one choice there: 'take the credit (usually better) or deduct instead' |
| Home mortgage interest and points (Form 1098 box 1 / 6) | Form 1098 statement; Mortgage interest credit (Form 8396); Home office (Form 8829) | The Form 1098 statement; this form adds only interest not on a statement |
| Real estate taxes | Form 1098 box 10; Home office (Form 8829); Rental & royalty income (vacation home split) | Form 1098 box 10 when present, confirmed here once |
| Date a home was sold / bought | Capital gain/loss (home sale) and Form 1099-S - not verified field by field | The home-sale entry; reuse the date here |
| Prior-year taxable income and filing status (repaid income) | Last year 1040 upload (Personal) | Last year 1040; shown here filled |
| Health insurance premiums paid by a self-employed person | Self-employed health insurance and retirement plans | That screen; this form says 'the part not deducted there is added for you' as a visible line with the amount |
| Did you live in <state> all of 2026? | State residency facts on Address (state only today) | Address |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Standard deduction amount, age 65, filing status | filing-status, identification (date of birth), reference data | Read-only result band with 'change' links |
| State and local income tax withheld | Forms W-2 box 17/19, W-2G, 1099 state boxes (already added by the backend) | Read-only line with the total and the number of statements |
| Home loan interest, points, January 1 balance, mortgage insurance | Form 1098 boxes 1, 6, 2, 5 (already used by the backend when the boxes are blank) | Read-only lines per lender; follow-up questions keyed on them |
| Property tax | Form 1098 box 10 | 'Your lender paid $3,900 of property tax - count it?' one click |
| Medicare premiums | Form SSA-1099 box 3 description / Form RRB-1099 (already shown as an info note when present) | Keep the existing note; move it into the read-only 'already counted' block |
| Charity carryover | last year's return done here (carryforward bridge) | Filled and tagged 'from your 2025 return' |
| Gambling winnings that cap the losses | Forms W-2G on file | 'Your winnings on file: $4,200 - losses count only up to that' |
| 'State income tax or sales tax' choice | address state (no-income-tax states) | Pre-chosen with the reason shown |
| Donated vehicle details | Form 1098-C (already a dropdown of the forms on file) | One card per Form 1098-C on file, pre-created |
| Excess deductions of a closed estate or trust | Schedule K-1 (Form 1041) box 11 code B total (already read) | Keep: section appears with the total; add 'all of it is <type>' shortcut for the usual single-category case |

## Input speed

- Typical user: A wage earner who rents (standard deduction) - and, second, a homeowner with one Form 1098 who may itemize.
- Today: Estimate. Renter: reads 8 boxes over 2.5 windows, answers up to 10 yes/no (3 status + 7 'Did you pay ...') or leaves them blank not knowing whether that is allowed, scrolls to the bottom for Save: about 10 clicks, 0 typed fields, 2-3 minutes of reading. Homeowner: the same 10 clicks plus 5-9 typed amounts (interest and points retyped from Form 1098, property tax, estimates, cash and property gifts, medical), 2 more yes/no about the loan, across about 5 windows.
- After: Estimate. Renter: reads the result band, 2 status clicks and 'None of these': 3 clicks, nothing typed, under 30 seconds. Homeowner: 2 status clicks, topics pre-ticked from statements, 3-5 typed amounts (property tax paid directly, gifts, estimates), loan questions pre-answered from box 2: about 6 clicks.
- Biggest saving: Telling the standard-deduction majority they are done after one question, and not retyping Form 1098 / W-2 figures.

## Quick wins

- Widen or replace the 'Deduction' dropdown so the chosen text is not cut ('Auto - the larger of standard o...').
- Drop the Schedule A line ranges from the eight section titles.
- Move 'Theft from an investment' inside a gate so its money box is not open to every filer.
- Add the 7.5%-of-income rule to the medical question.
- Add 'already counted from your Form 1098' wording at the mortgage boxes, as the taxes part does for W-2 withholding.
- Replace 'Family Head' with the person's name in the three places it shows; replace 'figured' with 'worked out'.
- Put the help icon right after the question text.
- Make Save the solid primary button and move it into view (sticky).
- Reword the three '(an older entry ...)' labels and remove the '2025 rate until confirmed' sentence from the miles help.
- List the form first in the Deductions sidebar.

## Bigger changes

- Result band fed by the last calculation: standard amount, itemized so far, which one wins.
- One 'Did you have any of these?' check-list replacing seven gate boxes; 'Less common situations' list for the rare parts.
- Statement-aware home loan and taxes sections (read-only lines, follow-ups keyed on statement amounts, limit question pre-answered).
- Merge the spouse copy; move 'could someone claim you' and blindness to the screens that own the person's facts.
- 'Paid by' asked under each amount on separate returns instead of a 17-row section.
- Single owner for gifts of property (the gift list) and foreign taxes (the credit screen).

## Questions for the owner

- May the page show figures from the last calculation (standard deduction, itemized total, which is used)? Example: 'Standard $16,100 - itemized so far $9,240 - we use the standard deduction.' The earlier live preview was removed because it disagreed with the calculation; this one would only repeat the calculation's own numbers.
- Should 'Could someone claim you as a dependent?' and 'blind' move to Filing status / Identification, since four other screens read them? Example: a student answers it once when describing themselves, not on the deductions page.
- Is it acceptable to end the form for a filer who ticks 'None of these', without showing the itemized questions at all? Example: a renter with one W-2 sees the result band, 2 questions and Save.
- For medical bills, may the question quote the person's own 7.5% threshold in dollars (from the return's income)? Example: income $65,000 -> 'more than about $4,900'.
- Should the reverse-mortgage choice be shown only to people 62 or older (from the date of birth)?
- When a Form 1098 is on file, should the typed interest box become 'interest not on a Form 1098' (added to the statement) instead of replacing it? Today a typed amount replaces the statement amount - which a user cannot know.

## Possible defects

- Home loan follow-ups are tied to typed amounts: with the interest box left blank and a Form 1098 on file (the case the backend fills in), 'Were your home loans more than $750,000 ...?', 'Was all of the home loan used to buy, build or improve the home?' and 'How were the points paid?' never appear (sd-interest.component.ts:49-56, :101). To verify how the calculation treats the unanswered questions.
- The mortgage label 'Mortgage interest (Form 1098 box 1)' leads users to retype the statement; the typed figure then replaces the statement figure for ALL Forms 1098 (Form1098RentalLink.java:147-150) - a user with two loans who types one loses the other on the return; only an advisory at calculation time (scheduleAAdvice) points at the difference.
- 'Theft from an investment' amount box is outside the casualty gate and shows on first open to every filer (sd-casualty.component.ts:136-139).
- 'Add another casualty' creates the card with 'Was it a federally declared disaster?' already answered Yes (addEvent sets casualtyEventIsFederallyDeclaredDisaster: true) - a pre-selected yes/no.
- 'Your cost of that property' (private foundation gift) is rendered in the row above the yes/no that reveals it (sd-charity.component.ts:75-81), so a box appears above the question just answered.
- Dual-status Yes shows 'Schedule A is used' while the dropdown still shows 'Auto' - two conflicting messages (seen in the expanded capture).
- The first dropdown's text is truncated at 1366 and 1440 (metrics truncatedSamples).
- Help icons take keyboard focus but have no key handler (click only) - from code, not tested live.
- Pressing Enter in any input saves the form (form ngSubmit; comment at form-standard-deductions.component.ts:535).
- Casualty items are numbered from 'Item 2' / 'Casualty 2' with no visible 'Item 1' / 'Casualty 1' heading for the loose first one.
- Help for medical miles exposes an internal caveat: '21 cents a mile, the 2025 rate, until the IRS rate for 2026 medical driving is confirmed'.

## Suggestions for the standard

- Add a rule for a result band: where the app can state the outcome of a form (which deduction is used, credit amount), it shows it at the top from the last calculation, labelled with its time - never from a second formula in the page.
- Add a rule for 'topic check-list' gates: when a form has more than three parallel optional parts, ask one multi-select question instead of one yes/no per part (S5 allows only one applicability question but does not say how to handle many parts).
- Add a rule that follow-up questions depend on the effective amount (statement + typed), not only on a typed box.
- Add a rule for thresholds: when an amount only counts above a floor or below a cap the app can compute (7.5% of income, $40,400), the question or a running line states the person's own figure.
- Add a rule for legacy fields: boxes kept only to show an old saved value are never labelled '(an older entry)'; they are migrated or shown as a one-time notice.
- S12 should say the first repeated item is a card too (not loose fields with numbering starting at 2).
- Say where per-item 'who paid' (separate returns) goes: under the amount, not a summary section.

## Tax wording to verify

- 'Could someone claim you as a dependent' must keep the IRS distinction between 'can be claimed' (Form 1040 checkbox, standard deduction worksheet) and 'is claimed' (student loan interest) - the two questions must stay separate.
- 'Blind' has the IRS definition (20/200 or a 20-degree field) - 'legally blind' is close but the help must keep the exact test.
- The $750,000 / $1,000,000 / $375,000 / $500,000 home-loan limits and the December 16, 2017 date are from Pub. 936; if the simple question drops the older-loan clause, a Yes must still lead to it, and a person with only pre-2017 loans between $750,000 and $1,000,000 must not be told part is disallowed.
- A state-declared disaster counts for 2026 (code note V627, IRC 165(h)(5)) but is not a 'qualified' disaster - plain wording must not merge the two.
- Dollar figures in proposed text (standard deduction $16,100 / $32,200 / $24,150, SALT limit $40,400, cash-gift $1,000 / $2,000, the 65-or-older addition) must come from reference data; the 65+ addition quoted in a rewrite is an example, not checked.
- 'Money you had to pay back' must keep the 'more than $3,000' and 'included in income in an earlier year' conditions (Pub. 525).
- Renaming 'Cash gifts to public charities' to 'Money you gave to charities' must still exclude private foundations and donor-advised funds for the Form 1040 line 12f amount.
- The medical threshold in dollars depends on AGI, which changes as the return is completed - the wording must say 'about' and fall back to the 7.5% rule.
- Deduct-or-credit for foreign and territory income tax is an either/or choice under the Schedule A instructions; moving the choice to the credit screen must keep it explicit.

## Not checked

- Live behaviour: nothing was run; reveal rules, Save messages and keyboard behaviour are from code.
- Not seen in screenshots: the K-1 (Form 1041) section, 'Deductions tied to one kind of income (territory income excluded)', 'Who paid - separate returns', the cash-only charity variant, the sales-tax path, and every reveal that needs a typed amount (premium shares, lodging nights, loan-limit balances, seller-financed lender, points type, Ponzi follow-ups, repaid-income year). The expanded capture answers every visible yes/no 'Yes' but types no amounts.
- Help popups were read for about half of the keys (standard, medical, taxes, mortgage); charity, casualty, other and paid-by help were not read in full.
- The intake spec yamls/12abcde-standard-deductions-taxpayer.yaml (901 lines) was only sampled (title and first sections); it still lists spouse indicators on the taxpayer form.
- Contrast figures are taken from findings/visual_deductions.md, not re-measured.
- Whether the calculation flags the unanswered loan questions when a Form 1098 fills the interest (possible defect 1).
- 1366 and 1920 captures were read through their metrics files only.

