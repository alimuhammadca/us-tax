# Additional deductions (Schedule 1-A)

- Tab: taxpayer | Section: Deductions | Form id: `additional-deductions-taxpayer`
- Component: `us-tax-ui/src/app/forms/form-additional-deductions.component.html:1 (template) + form-additional-deductions.component.ts:68; help in data/additional-deductions-help.ts`
- Spouse copy: `additional-deductions-spouse (and additional-deductions-dependent on a dependent's tab)` - Seen (screens/spouse/additional-deductions-spouse.default.png): in the test household (not a joint return) the spouse copy shows only 'Who can take them' and 'Car loan interest', yet the subtitle still says 'Tell us about your spouse's tips, overtime and car loan; the senior deduction is figured from the date of birth.' - it promises three parts and a senior deduction that are not on the page. On a joint return (from code) the spouse copy carries the spouse's own Tips and Overtime parts and Senior line; vehicles are per person. Title is '(spouse)' in lower case, not the spouse's name. The dependent copy (from code) shows only a note box 'On <name>'s own return' and the car loan part.
- Purpose: Four new deductions for 2026 that you can take even with the standard deduction: tips you earned, overtime pay, interest on a loan for a new car, and an extra amount if you are 65 or older.
- Who needs it: Common: anyone paid tips or overtime (servers, hourly workers), anyone who took a loan after 2024 for a new US-assembled car, and everyone 65 or older (automatic). A filer with none of these (also common) needs three No answers at most.
- Proposed name: **Tips, overtime and car loan interest** - Extra deductions for tips, overtime pay and interest on a new-car loan - you get them even with the standard deduction.
- Placement: stay in Deductions, renamed 'Tips, overtime and car loan interest' and listed second (after Standard deduction or itemizing); merge the spouse copy as a 'Your spouse' block on a joint return. Consider moving the car-loan part next to the other vehicle screens if a guided flow is adopted.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Two note-only boxes push the first question to y 642 (S3 asks for 500); full-width boxes with 298 px inputs; 48 px between five boxes that mostly hold one line; statement lists render as a bullet list with boxes inside the bullets; borderless inputs. |
| language | 2 | 'qualified tips', 'qualified overtime pay ... (overtime the FLSA requires)', 'box 12 code TP', 'specified service business', 'first lien', 'gross vehicle weight rating', 'Interest deducted on Schedule C (business)', a web address inside a question, and a subtitle that ends 'They go on Schedule 1-A (Additional Deductions)'. |
| sections | 3 | Tips / Overtime / Car loan are real topics with plain titles - good. But 'Who can take them' and 'Senior deduction' are boxes with no questions, and each vehicle is a top-level box beside its parent instead of an item inside 'Car loan interest'. |
| flow | 3 | Gate first, then details - sound. But the tips eligibility questions come before the user is shown the tips the app found, and the car conditions are asked one by one after the amount, with the disqualifying facts (assembled in the US, new) not first. |
| speed | 3 | Tips on Forms W-2 are read automatically (good); overtime on the same Forms W-2 must be typed (and the typed figure is then ignored when a statement has code TT); a car loan needs 17 characters of VIN, a date, an amount and 7 clicks per vehicle. |
| relevance | 3 | Parts are hidden by filing status and for dependents (good). But the gates are not answered from statements (a W-2 with code TP or TT settles them), the senior box shows to people under 65, and the foreign-income note shows to everyone. |
| consistency | 3 | Shared header, bar and section look; but its own grid class, own note classes (.pointer-note, .field-warning), 48 px section gaps where Standard or itemized uses 24, vehicles as sections while sibling forms use row cards, and a title that drops '(Schedule 1-A)' while the sidebar has it. |

## Today

The page opens with a 2-line subtitle and two boxes that ask nothing: 'Senior deduction' (one sentence: 'Born 1990-01-01 (Identification): you are under 65 at the end of 2026 - no senior deduction.') and 'Who can take them' (one sentence about excluded foreign income). The first question - 'Did you receive qualified tips in 2026?' - sits at y 642, below the first window fold at 1366x768. Three more boxes follow, 'Tips', 'Overtime' and 'Car loan interest', each one yes/no with a Clear pill, 48 px apart. Yes answers open: for tips two eligibility yes/no in IRS wording and lists of Forms W-2 / 1099 with tip boxes; for overtime two amount boxes keyed to W-2 and 1099 box codes; for the car loan a separate 'Vehicle 1' box with VIN, interest, loan date, six yes/no conditions, three 'already deducted on Schedule C / E / F' boxes and a refinance block. All open the page is 2,535 px with 24 inputs.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Senior deduction | always (hidden on a separate return and on a dependent's copy) | 0 | A sentence, a link to Identification and a help icon. Shown even when the answer is 'no senior deduction' - a box about something that does not apply. The date of birth is printed as 1990-01-01. |
| Who can take them | always | 0 | Notes only: the separate-return rule, the ITIN rule (each only when it applies) and - for everyone - 'Income excluded on Foreign income or Income earned in a US territory is added back for the income limits automatically.' For nearly all filers this box holds one sentence that does not concern them. |
| Tips | 'Did you receive qualified tips in 2026?' | 9 | On Yes: 'Is the occupation on the IRS list of occupations that customarily received tips (IRS.gov/TippedOccupations)?', 'Were the tips earned in (or working for) a business in health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services or brokerage?', then up to three statement lists (Forms W-2 code TP; Forms 1099 with mixed occupation codes; Forms 1099 marked as tips), each row with its own box, then 'Tips in your own business, on a Form 1099-NEC, 1099-MISC or 1099-K not entered' and up to three more conditional boxes. |
| Overtime | 'Did you receive qualified overtime pay in 2026 (overtime the FLSA requires)?' | 3 | Two typed amounts: 'Qualified overtime on Form W-2 (box 12, code TT)' and 'Qualified overtime on Form 1099-NEC (box 1d) or Form 1099-MISC (box 14)'. The note shows the W-2 box 1 wages total, not the code TT amount the app already holds. |
| Car loan interest | 'Did you pay interest in 2026 on a loan taken out after December 31, 2024 to buy a new vehicle for personal use?' | 1 | A box holding only the yes/no; the vehicles appear as separate sibling boxes below it. |
| Vehicle 1 (- VIN ...) | car loan gate Yes; one box per vehicle, 'Add a vehicle' below | 16 | VIN, interest, loan date; six conditions (new, type and weight, US final assembly, personal use, first lien, loan in the buyer's name); 'Interest deducted on Schedule C / E / F' x3; 'Was the loan refinanced?' + 3 boxes. A good live verdict line appears when a condition fails ('This vehicle doesn't qualify (...), so its interest is left out.'). |

Counts: sections 6, questions default 3, questions all open 24, help icons 26, notes 7, words all open 450, height default px 1188, height expanded px 2535, first question y px 642

## Findings

- **[High / layout / effort S]** The first two boxes ask nothing. 'Senior deduction' holds one sentence and 'Who can take them' one sentence about foreign income; together with the subtitle they take 500 px, so the first question ('Did you receive qualified tips in 2026?') starts at y 642 - below the fold at 1366x768.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png; data/metrics/additional-deductions-taxpayer.default.json first control y 642.1
  - Recommendation: Remove both boxes. Put the senior result in a one-line result band at the top only when the person is 65 or older; move the eligibility rules to the place they bite (see next findings). (S3 S10 S7)
- **[Medium / relevance / effort S]** The senior box is shown to people who are not seniors: 'Born 1990-01-01 (Identification): you are under 65 at the end of 2026 - no senior deduction.' It also prints the date of birth in ISO form.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png (y 383); us-tax-ui/src/app/forms/form-additional-deductions.component.ts:197-205
  - Recommendation: Say nothing when under 65. When 65 or older: 'You are 65 or older, so up to $6,000 is added for you automatically.' Dates as MM/DD/YYYY. (S7 S15)
- **[Medium / relevance / effort S]** 'Income excluded on Foreign income or Income earned in a US territory is added back for the income limits automatically.' is shown to every filer in its own titled box.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png (y 531); us-tax-ui/src/app/forms/form-additional-deductions.component.html:38-42
  - Recommendation: Show only when one of those two screens has an exclusion, as one line under the result; otherwise nothing. (S7 S21)
- **[High / prefill / effort M]** Overtime: the user is asked to type 'Qualified overtime on Form W-2 (box 12, code TT)' although the Forms W-2 are on file and the tips part reads box 12 code TP from the same forms. The note shows only 'Your Forms W-2 show $1,000.00 of wages in box 1, overtime included.' According to the help, when a statement has code TT 'the statement amounts are then used and the amounts typed here are not' - so the box can be filled in and silently ignored.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png (y 1237-1300); us-tax-ui/src/app/forms/form-additional-deductions.component.html:161-176; us-tax-ui/src/app/data/additional-deductions-help.ts:126-130; us-tax-be Schedule1AStatementCodes.java:189-207
  - Recommendation: Mirror the tips part: list each Form W-2 with its code TT amount ('counted automatically'), and show a typed box only for overtime not on any statement entered. Never show a box whose value is ignored. (S9 S26)
- **[High / reveal / effort M]** The three gates are asked from zero although statements often settle them: a Form W-2 with box 12 code TP means tips, code TT means overtime, a Form 1098-VLI (Vehicle Loan Interest Statement) means a car loan (the dependent note says it 'fills a vehicle with the same VIN').
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.html:26-27, :51, :159, :194; us-tax-ui/src/app/forms/form-additional-deductions.component.ts w2Rows
  - Recommendation: Pre-answer each gate from statements and say why: 'Your Form W-2 from Acme shows $3,400 of tips (box 12 code TP) - counted.' Ask the question only when nothing is on file. (S5 S9)
- **[High / language / effort S]** Gate wording uses the law's adjectives: 'Did you receive qualified tips in 2026?', 'Did you receive qualified overtime pay in 2026 (overtime the FLSA requires)?' A worker knows whether they got tips or overtime, not whether they were 'qualified' or what the FLSA is.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png; us-tax-ui/src/app/forms/form-additional-deductions.component.html:51, :159
  - Recommendation: Ask the plain fact ('Were you paid tips in 2026?', 'Were you paid overtime in 2026?') and let the follow-ups and statements decide what qualifies. (S14 S20)
- **[High / language / effort M]** The two tips eligibility questions ask the user to do research and to classify a business: 'Is the occupation on the IRS list of occupations that customarily received tips (IRS.gov/TippedOccupations)?' and 'Were the tips earned in (or working for) a business in health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services or brokerage?' - followed by the warning 'Tips from a specified service business aren't qualified tips, so they aren't deducted.'
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png (y 742-882); us-tax-ui/src/app/forms/form-additional-deductions.component.html:53-55
  - Recommendation: Replace the first with a pick list of the common tipped jobs (server, bartender, hair stylist, driver, hotel staff ... 'my job is not listed') and pre-answer it from the occupation code on the Form W-2 (box 14b) when present. Reword the second as 'Did you earn these tips working in one of these fields?' with the list as tick boxes. (S14 S20 S26)
- **[Medium / flow / effort M]** For a vehicle, the knock-out facts come after the typing: VIN (17 characters), interest and loan date are asked first, then six yes/no conditions one after another, any No of which makes the vehicle not count. 'Did its final assembly take place in the United States?' - the condition most cars fail - is third.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png t1 (y 415-830); us-tax-ui/src/app/forms/form-additional-deductions.component.html:206-232
  - Recommendation: Ask the three knock-outs first as one compact block (bought new? for personal use? assembled in the US - 'check the window sticker or the VIN: we can tell from the first character'), stop with a kind message on a No, and only then ask VIN, date and interest. (S11 S26)
- **[Medium / prefill / effort M]** The app could answer some vehicle conditions itself: the first character of the VIN shows the country of final assembly (1, 4, 5 = United States), the loan date already drives a verdict ('the loan is from before January 1, 2025'), and a Form 1098-VLI on file carries VIN and interest.
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.ts:215-226 (vehicleExcluded uses the loan date only); us-tax-ui/src/app/forms/form-additional-deductions.component.html:27
  - Recommendation: Derive what can be derived and show it as an answer with its reason ('VIN starts with 5 - assembled in the United States'), leaving the user to confirm. (S5 S26)
- **[Medium / sections / effort M]** Vehicles are separate top-level boxes ('Vehicle 1') placed after a 'Car loan interest' box that contains only the yes/no; 'Add a vehicle' floats under the last vehicle outside any box; each vehicle has both 'Clear' and 'Remove' pills 8 px apart.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png t1 (y 165-1205); us-tax-ui/src/app/forms/form-additional-deductions.component.html:189-287
  - Recommendation: One 'Car loan interest' section: the gate, then vehicle cards inside it ('Vehicle 1 - 2025 Ford F-150, VIN ...5123'), Add at the bottom of the section, Remove only. (S10 S12)
- **[Medium / language / effort S]** Vehicle labels use lender and tax words: 'Is the loan secured by a first lien on the vehicle?', 'Is it a car, minivan, van, SUV, pickup truck or motorcycle with a gross vehicle weight rating under 14,000 lbs?', 'Is it new - its original use starts with the buyer (not a used vehicle)?', 'Interest deducted on Schedule C (business)', 'Interest deducted on Schedule E (rental, royalty, partnership, S corporation)'.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png t1; us-tax-ui/src/app/forms/form-additional-deductions.component.html:230-258
  - Recommendation: Plain versions in label_rewrites; fold the three 'already deducted' boxes into one question 'Did you also deduct any of this interest for a business, rental or farm?' that opens them. (S14 S6)
- **[Medium / relevance / effort S]** Three boxes 'Interest deducted on Schedule C / E / F' are open on every vehicle although the car must be for personal use and most filers have no business, rental or farm.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png t1 (y 886-940); us-tax-ui/src/app/forms/form-additional-deductions.component.html:238-260
  - Recommendation: Hide unless the return has a business, rental or farm; otherwise behind one yes/no. (S7)
- **[Medium / layout / effort M]** Statement rows in the tips part are a bullet list: a green link, a colon, 'box 12 code TP $0.00', and - for some rows - an input box, warnings in amber and a dropdown inside the bullet. The sample shows 'Form W-2, employer: box 12 code TP $0.00', i.e. a statement with no tips listed as a tips source.
  - Evidence: screens/deductions/additional-deductions-taxpayer.expanded.png t0 (y 907-940); us-tax-ui/src/app/forms/form-additional-deductions.component.html:56-115
  - Recommendation: Use the shared 'from your statements' block: one row per statement with employer name, amount right-aligned and a 'change' link; leave out statements with nothing in the box; put any follow-up question under the row, not inside a bullet. (S9 S13)
- **[Medium / other / effort M]** No result is shown: the form never says what the tips, overtime, car-loan or senior deduction comes to or that an income limit reduced it (tips cap $25,000, overtime $12,500 / $25,000, car loan $10,000, phase-outs above $150,000 / $100,000). The code comments say an estimate panel was removed.
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.ts:60-66; us-tax-ui/src/app/data/additional-deductions-help.ts:43-50
  - Recommendation: After a calculation show one line per part from the return itself: 'Tips counted: $3,400. Overtime counted: $1,250. Car loan interest: $2,100. Senior: $0.' (S13)
- **[Medium / consistency / effort S]** Screen title 'Additional deductions (E2E)' vs sidebar 'Additional deductions (Schedule 1-A)'; neither name says what is inside. The Incomes section has another item called 'Tips' (unreported tips, Form 4137), so 'Tips' exists in two places with different meanings.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png (sidebar 'Tips' in Incomes and the 'Tips' section here)
  - Recommendation: Rename to 'Tips, overtime, car loan and senior deductions'; rename the Incomes item to 'Tips not reported to your employer'. (S1 S14)
- **[Medium / validation / effort S]** A VIN error shows under the box while typing ('A VIN is 17 letters and digits, without I, O or Q. Without a valid VIN this vehicle's interest is not deducted.') - good - but other gaps appear only after Save as one banner sentence: 'Saved. Still to answer: the occupation question; whether the tips came from a specified service business; vehicle 1: VIN, interest, loan date, the conditions'.
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.html:213; us-tax-ui/src/app/forms/form-additional-deductions.component.ts:508-531, :608
  - Recommendation: Keep the inline VIN check (show it on leaving the box, not on the first keystroke); turn the Save message into a list of links and use the user's words ('your job', not 'the occupation question'). (S23 S24)
- **[Low / language / effort S]** The subtitle is three sentences and ends with a form reference: 'New for 2026: deductions for qualified tips, qualified overtime pay, interest on a loan for a new car, and seniors 65 or older. Tell us about your tips, overtime and car loan; the senior deduction is figured from the date of birth. They go on Schedule 1-A (Additional Deductions).' On the spouse copy without the tips / overtime parts the same text is shown.
  - Evidence: screens/deductions/additional-deductions-taxpayer.default.png; us-tax-ui/src/app/data/additional-deductions-help.ts:34-38; screens/spouse/additional-deductions-spouse.default.png
  - Recommendation: One sentence built from the parts actually on the page. (S1 S21)
- **[Low / accessibility / effort M]** From code: help icons are focusable <i> elements with click only; each vehicle yes/no shares the help key 'vehicle', so six icons open the same long popup; yes/no labels point at a div; the note colour and 13.6 px size are faint.
  - Evidence: us-tax-ui/src/app/forms/form-additional-deductions.component.html:294-330
  - Recommendation: Real buttons for help, one help per group of conditions, named radio groups. (S21 S22 S25)

## Proposed form

1. **What we already know (result band, no questions)** - shown when: only the lines that apply
   - (read-only, age 65+) You are 65 or older: up to $6,000 is added automatically.
   - (read-only) Tips on your W-2s: $3,400 (Acme Diner) - counted. Overtime on your W-2s: $1,250 (Acme Diner) - counted.
   - (read-only, separate return) Because you file separately, only the car loan deduction is available.
   - (after a calculation) Counted on your return: tips $3,400, overtime $1,250, car loan $2,100.
   - _Replaces 'Senior deduction' and 'Who can take them'. If nothing applies, the band is absent and the first question is in the first window._
2. **Tips** - shown when: hidden on a separate return and on a dependent's copy; gate pre-answered Yes when a W-2 has code TP or a 1099 is marked as tips
   - Were you paid tips in 2026? (Yes / No)
   - -> What job did you earn them in? (pick list; pre-chosen from the W-2 occupation code when present; 'not listed' ends with 'these tips can't be deducted')
   - -> Did you earn them working in health care, law, accounting, performing arts, consulting, sports or finance? (tick list / None)
   - -> (read-only) tips found on each statement, with a follow-up box only for a statement that mixes jobs
   - -> Tips from your own business that are not on a statement you entered ($, optional) -> which business
   - _The business net-income limit stays worked out; asked only when it cannot be._
3. **Overtime** - shown when: hidden on a separate return and on a dependent's copy; gate pre-answered Yes when a W-2 has code TT
   - Were you paid overtime in 2026 (extra pay for more than 40 hours in a week)? (Yes / No)
   - -> (read-only) overtime shown on each W-2 (box 12 code TT)
   - -> Overtime premium pay not on a statement you entered ($, optional)
   - _No typed W-2 box when a W-2 is on file._
4. **Car loan interest** - shown when: always (the only part on a separate return and on a dependent's copy)
   - Did you pay interest in 2026 on a loan for a new car, truck or motorcycle you bought in 2025 or 2026? (Yes / No)
   - -> per vehicle card: Did you buy it new? Is it mainly for personal use? Was it assembled in the United States? (three quick questions; a No stops the card: 'This vehicle doesn't qualify because ...')
   - -> VIN (17 characters; we check it and read the assembly country from it)
   - -> Date you took out the loan; interest you paid in 2026 ($)
   - -> Is the loan in your name and secured by the vehicle? (one combined check, split only on No)
   - -> Less common: the loan was refinanced (old balance, new amount, old loan date); I took over the loan from someone who died; I also deducted part of this interest for a business, rental or farm
   - _Vehicle cards live inside this section; a Form 1098-VLI on file creates the card filled in._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Did you receive qualified tips in 2026? | Were you paid tips in 2026? | 'Qualified' is for the app to decide. |
| Is the occupation on the IRS list of occupations that customarily received tips (IRS.gov/TippedOccupations)? | What job did you earn the tips in? (pick from the list) | Don't send the user to a website to answer a yes/no. |
| Were the tips earned in (or working for) a business in health, law, accounting, actuarial science, performing arts, consulting, athletics, financial services or brokerage? | Did you earn these tips working in any of these fields? Health care - Law - Accounting - Performing arts - Consulting - Sports - Finance or investing - None of these | A 26-word sentence becomes a tick list; 'actuarial science' can live in help. |
| Tips in your own business, on a Form 1099-NEC, 1099-MISC or 1099-K not entered | Tips you earned in your own business that are not on a statement you entered | Form numbers move to help. |
| Did you receive qualified overtime pay in 2026 (overtime the FLSA requires)? | Were you paid overtime in 2026 (extra pay for working more than 40 hours in a week)? | FLSA is unknown; the 40-hour rule is how people recognise it. |
| Qualified overtime on Form W-2 (box 12, code TT) | (read-only when a W-2 is on file) Overtime on your Form W-2 from <employer>: $1,250 | The app has the figure. |
| Qualified overtime on Form 1099-NEC (box 1d) or Form 1099-MISC (box 14) | Overtime premium pay not shown on a statement you entered | Box codes go in help. |
| Did you pay interest in 2026 on a loan taken out after December 31, 2024 to buy a new vehicle for personal use? | Did you pay interest in 2026 on a loan for a new car, truck or motorcycle you bought in 2025 or 2026? | Shorter; the exact date test is applied from the loan date. |
| Is it new - its original use starts with the buyer (not a used vehicle)? | Did you buy it new (not used)? | Legal phrase 'original use'. |
| Is it a car, minivan, van, SUV, pickup truck or motorcycle with a gross vehicle weight rating under 14,000 lbs? | Is it an ordinary car, van, SUV, pickup or motorcycle (not a heavy truck over 14,000 lbs)? | Almost always Yes; say the exception. |
| Is the loan secured by a first lien on the vehicle? | Is the vehicle itself the security for the loan (a normal car loan, not a personal loan or credit card)? | 'First lien' is lender language. |
| Was the loan taken out by the buyer (in their name)? | Is the loan in your name? | Second person. |
| Interest deducted on Schedule C (business) / Schedule E (...) / Schedule F (farm) | Did you also deduct part of this interest for a business, rental or farm? -> how much | Three always-open boxes become one question. |
| Senior deduction / Who can take them (section titles) | (remove; one line in the result band when it applies) | Boxes without questions. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| New for 2026: deductions for qualified tips, qualified overtime pay, interest on a loan for a new car, and seniors 65 or older. Tell us about your tips, overtime and car loan; the senior deduction is figured from the date of birth. They go on Schedule 1-A (Additional Deductions). | shorten | Extra deductions for tips, overtime pay and interest on a new-car loan. You get them even with the standard deduction. |
| Born 1990-01-01 (Identification): you are under 65 at the end of 2026 - no senior deduction. | cut |  |
| Income excluded on Foreign income or Income earned in a US territory is added back for the income limits automatically. | move to help | (help, and one line only when an exclusion exists) Income you excluded as earned abroad is counted when we check the income limits. |
| Tips from a specified service business aren't qualified tips, so they aren't deducted. | shorten | Tips earned in these fields can't be deducted, so we will leave them out. |
| Qualified tips on your Forms W-2 (Wage and Tax Statement), box 12 code TP - counted automatically: | shorten | Tips on your W-2s - already counted: |
| Your Forms W-2 show $1,000.00 of wages in box 1, overtime included. | cut | Replace with the code TT amounts per W-2. |
| If a defective vehicle was replaced under a state lemon law, enter the replacement vehicle's VIN. | move to help | (help on VIN) If the car was replaced under a lemon law, use the replacement car's VIN. |
| On a married-filing-separately return only the car loan interest deduction can be taken - tips, overtime and the senior deduction need a joint return. | shorten | Because you are married and filing separately, only the car loan deduction is available. Tips, overtime and the senior deduction need a joint return. |
| Help 'Qualified overtime' / 'Car loan interest' / 'Who can take them and the income limits' (each well over 100 words) | shorten | Under 80 words each, with one example ('You earned $30 an hour and $45 for overtime hours: the extra $15 an hour is what counts'). |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| 'Senior deduction' box / line | the person is under 65 (say nothing), or on a separate return or dependent copy (already hidden) | identification date of birth - already read (us-tax-ui/src/app/forms/form-additional-deductions.component.ts:197) |
| 'Who can take them' foreign-income note | no exclusion is entered on Foreign income or Income earned in a US territory | foreign-earned-income-* and possession-residence-exclusion-* forms |
| Tips and Overtime parts | married filing separately; a dependent's own copy - done today | filing-status (us-tax-ui/src/app/forms/form-additional-deductions.component.ts perPersonParts) |
| Typed box 'Qualified overtime on Form W-2 (box 12, code TT)' | any Form W-2 for this person is on file (the statement amount is used and the typed one ignored) | W-2 statements, box 12 code TT (backend Schedule1AStatementCodes) |
| 'Interest deducted on Schedule C / E / F' boxes | the return has no business, rental or farm | business-income-*, rental-income-*, farm-income-* forms |
| 'Business the tips came from' / 'Net income of the business' | no business tips entered or one business only - done today | us-tax-ui/src/app/forms/form-additional-deductions.component.ts asksBusiness / asksTradeLimit |
| Tips part for a person with an ITIN | the number on Identification is an ITIN: replace the questions by one sentence | identification SSN (hasItin already computed) |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Vehicle identification number, purchase / loan dates | Clean vehicle credit (Form 8936), Noncash charity (Form 8283) - three VIN boxes with three placeholders | A shared 'vehicle' item reused by the three screens, or at least one VIN control |
| Occupation in which tips were earned | Form W-2 box 14b occupation code (statement); Tips (Form 4137) screen in Incomes | The W-2 statement; shown here read-only |
| Which business the tips came from | Business income (Schedule C) list | Business income; picked from its list (done today) |
| Date of birth / SSN type | Identification | Identification (already read, not re-asked - good) |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Tips gate and amounts | Forms W-2 box 12 code TP; Forms 1099 marked as tips | Already listed; add pre-answering the gate and hiding zero rows |
| Overtime gate and amounts | Forms W-2 box 12 code TT; Form 1099-NEC box 1d / 1099-MISC box 14 | Read-only rows like the tips list |
| Tipped occupation | W-2 box 14b occupation code | Pre-chosen in the job pick list |
| Vehicle VIN and interest | Form 1098-VLI (Vehicle Loan Interest Statement) | Vehicle card created and filled, tagged 'from your statement' |
| Assembled in the United States | first character of the VIN (to confirm with the owner) | Shown as an answer with its reason; user can override |
| Senior deduction | date of birth | One line in the result band |

## Input speed

- Typical user: An hourly employee with tips and overtime on one Form W-2 and no new-car loan.
- Today: Estimate: scroll past two note boxes; 3 gate clicks; 2 tips eligibility clicks (after looking up the IRS list); type the overtime amount by finding box 12 code TT on the paper W-2 (1 typed field that the app then ignores); Save at the bottom - about 6 clicks, 1 typed field, 1.5 windows.
- After: Estimate: gates pre-answered from the W-2; pick the job (1 click, often pre-chosen), 'None of these' fields (1 click), car loan No (1 click), Save - 3 clicks, nothing typed, one window.
- Biggest saving: Reading tips and overtime straight from the W-2 and replacing the 'IRS list' question with a pick list.

## Quick wins

- Delete the 'Senior deduction' box for people under 65 and the 'Who can take them' box when no rule applies.
- Reword the three gates without 'qualified' and 'FLSA'.
- Show each W-2's code TT overtime the way code TP tips are shown, and hide the typed W-2 overtime box when a W-2 is on file.
- Hide statement rows with $0.00 of tips.
- Show dates as MM/DD/YYYY in the senior line and loan date boxes.
- Make the subtitle match the parts actually shown (spouse / dependent copies).
- Rename the page and the sidebar item so the name says what is inside.

## Bigger changes

- Pre-answer the gates from statements (W-2 codes TP / TT, Form 1098-VLI).
- Job pick list in place of the 'IRS list' yes/no; field tick list in place of the 26-word question.
- Vehicle cards inside the car-loan section with knock-out questions first and VIN-derived assembly country.
- Result lines from the calculation for each of the four deductions.

## Questions for the owner

- May the screen stop asking for W-2 overtime when a W-2 is on file? Today a typed amount is ignored once any statement shows code TT - example: W-2 shows TT $1,250, user types $1,400, the return uses $1,250 and says nothing.
- May the tipped-occupation question become a pick list of jobs taken from the IRS list, with the code read from W-2 box 14b? Example: a bartender sees 'Bartender' already chosen.
- May the app read 'assembled in the United States' from the VIN's first character (1, 4 or 5) and only ask when it cannot tell?
- Should the senior deduction be shown here at all for people under 65? Proposed: say nothing.
- Rename the sidebar item (today 'Additional deductions (Schedule 1-A)')?

## Possible defects

- A typed 'Qualified overtime on Form W-2 (box 12, code TT)' is accepted and saved but not used when a statement carries code TT (help text, additional-deductions-help.ts:126-130) - the screen gives no sign.
- Spouse copy subtitle promises 'your spouse's tips, overtime and car loan; the senior deduction ...' while only the car loan part is shown (screens/spouse/additional-deductions-spouse.default.png).
- The tips list shows a statement with no tips: 'Form W-2, employer: box 12 code TP $0.00' (expanded capture) - and the link text reads 'Form W-2, employer' (test data with no employer name, or a fallback label).
- Date of birth printed as '1990-01-01'.
- Car-loan 'Clear' removes all vehicles after one generic confirm ('Clear this section?') that does not say vehicles will be deleted (clearKeys, us-tax-ui/src/app/forms/form-additional-deductions.component.ts:500-506).
- The help icon of the senior line touches the link arrow ('Identification ->(i)') - seen.

## Suggestions for the standard

- State that a box whose value the calculation will ignore must not be shown (or must say so).
- Add a pattern for 'answered from a statement' gates: the gate shows as answered with its source and a 'not right?' link.
- Add a rule against section cards that contain only notes (S10 forbids a single yes/no in a box; a box with zero questions is worse).
- Define the page subtitle as built from the parts present for this person (copies for spouse / dependent must not reuse the full text).

## Tax wording to verify

- 'Qualified tips' has conditions (listed occupation, not a specified service business, reported on a statement, voluntary) - plain gates must still lead to every one of them.
- 'Qualified overtime' is only the premium part required by FLSA section 7 (the 'half' of time-and-a-half) - 'extra pay for more than 40 hours' is a simplification; state overtime rules and double time must stay excluded (help).
- Car loan: 'bought in 2025 or 2026' is not the statutory test (loan incurred after December 31, 2024, original use, first lien, final assembly in the US, under 14,000 lbs) - the loan date and conditions must still be collected.
- Reading final assembly from the VIN's first character is an approximation the IRS does not name; the instructions point to the window sticker / VIN decoder - keep a user override.
- Dollar caps and phase-outs quoted ($25,000, $12,500 / $25,000, $10,000, $6,000, $150,000 / $300,000, $100,000 / $200,000, $75,000 / $150,000) come from CLAUDE.md constants and help text, not re-checked against the 2026 instructions.

## Not checked

- Nothing run live; behaviour is from code.
- Not seen: the Forms 1099 tip lists, mixed-occupation boxes, business dropdowns, territory boxes, the ITIN and separate-return notes, the refinance block filled, a failing-vehicle verdict, the dependent copy.
- The TypeScript beyond the template getters and missingAnswers (statement loading, save normalisation) was only skimmed; the YAML yamls/13b-additional-deductions-taxpayer.yaml was not read.
- Whether a Form 1098-VLI statement screen exists and how it fills a vehicle (taken from the dependent note text).

