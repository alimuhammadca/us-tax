# Capital gain/loss

- Tab: taxpayer | Section: Incomes | Form id: `capital-gain-loss-taxpayer`
- Component: `C:/us-tax/us-tax-ui/src/app/forms/form-capital-gain-loss-taxpayer.component.ts:44`
- Spouse copy: `capital-gain-loss-spouse` - Separate file (form-capital-gain-loss-spouse.component.ts) with the same structure; question and row definitions are shared (utils/capital-gain-loss-screen.ts) so wording stays in step. Expanded capture 7,100 px vs 7,117 px. The dependent tab (capital-gain-loss-dependent) reuses the family-head file with the child's name. Home-sale rows carry 'On a joint return: did the spouse also live there ...' and 'Married filing separately: your share of this sale (%)' on both copies, so a jointly owned home can be entered on either tab.
- Purpose: Confirm what you sold in 2026 - shares, funds, crypto, a home or land - so we can work out your gain or loss; most of it comes from your broker's statements.
- Who needs it: Anyone who sold investments or a home, has mutual funds that paid capital gain distributions, or has a loss carried from last year (common among investors, occasional overall). Most of the page - straddles, futures contracts, opportunity funds, collectibles, bad debts, condemned property - applies to very few (rare to very rare).
- Proposed name: **Sales of investments and property** - Shares, funds, crypto, a home or land you sold in 2026 (capital gains and losses).
- Placement: split into: (1) 'Sales of investments and property' - stays in Incomes; (2) 'Futures and straddles (Form 6781)' and (3) 'Opportunity fund investments' - separate screens opened from the less-common list, hidden otherwise. Home sales could later become their own item ('Sold your home') because users look for it by that name.

## Scores (1 poor - 5 good)

| Area | Score | Why |
|---|---|---|
| layout | 2 | Shared card kit and a three-column 287-298 px grid inside rows; gate at y = 383. But 15 money boxes at 943 px in 'Less common situations', pale grey section intros, an UPPERCASE H5 sub-heading, a tick-box floating in the third column in place of a date ('Bought at different times (VARIOUS)'), and 7,117 px when open. |
| language | 3 | Many labels are plain ('What was sold', 'Date sold', 'Was any sale at a loss?', 'Did a personal loan you made become worthless in 2026?'). Many are not: 'Reporting category (Form 8949 box)', 'Adjustment code', 'constructive sale (a short sale against the box ...)', 'Unrecaptured section 1250 gain', 'Form 6781 line 4 adjustment', 'Short-term loss carried over (worksheet line 8)'. |
| sections | 2 | Ten cards plus nine repeated lists, with H5 used both for sub-sections and for each row title; unrelated specialist topics (straddles, futures, opportunity funds) share the page with ordinary share sales. |
| flow | 2 | Gate, statements, then routing questions, then details - a workable skeleton, but the user answers up to 17 Yes/No (9 + 8) before entering anything, and the commonest manual task (a home sale, a loss carried over) sits among rare cards. |
| speed | 2 | Statements carry most data and are listed with links; the loss carryover and return-of-capital rows can be filled from data. Against that: the 17 routing questions, a 12-option category list and a 19-option code list per manual sale, and up to 22 fields per home sale. |
| relevance | 2 | Some good conditions (home sales only with a Form 1099-S; employer shares only with a sale on file). But 'Return of capital' and 'Less common situations' are always open, and 'What happened' asks facts the statements already show. |
| consistency | 3 | Built on the shared kit (20 px radios, cards, pills, date picker). Deviations: three names for the form, UPPERCASE sub-heading, H5 for two levels, pale intros, Clear + Remove on rows, 943 px amounts. |

## Today

The longest form in the batch: 856 px closed, 7,117 px (8.8 screens) with every gate at Yes, 89 questions and 90 help icons. It opens with a three-line intro and one 38-word Yes/No. Yes opens 'Your statements' - with nothing on file, nine Yes/No questions ('Did you get a Form 1099-B or 1099-DA?' / 'Have you entered it under Statements?' for four form types, then 'Have you entered every ... you got? *') - and 'What happened in 2026', seven more Yes/No that the statements could mostly answer. Their answers open up to seven further cards: opportunity-fund rows, 'Home and land sales (Form 1099-S)' (only with a Form 1099-S on file), 'Sales to report yourself (Form 8949)' (10-13 fields per sale), 'Employer shares sold', 'Loss carried over from 2025', 'Return of capital and liquidating distributions', 'Gains and losses from other forms' (with Form 6781 straddle and futures rows) and 'Less common situations' (21 fields, 15 of them 943 px money boxes). Three names are used for the form: sidebar 'Capital gain/loss', title 'Capital gain or loss', section 'Capital gains and losses'.

| Section | Opens when | Questions | Remark |
|---|---|---|---|
| Capital gains and losses | always | 1 | Gate: one sentence listing four different situations (sold property, capital gain distributions, loss carried over, opportunity fund held since 2018-2025). |
| Your statements | gate = Yes | 9 | With statements: linked list with details and 'N entered' lines (good). Without: nine Yes/No about receiving and entering forms. |
| What happened in 2026 | gate = Yes | 8 | Seven routing Yes/No ('Was any sale at a loss?', 'Is there an amount in box 2b, 2c or 2d of a Form 1099-DIV?') plus 'Will you fill in Form 8997 yourself and attach it to the return? *'; opportunity-fund rows nested here. |
| Home and land sales (Form 1099-S) | a Form 1099-S is on file or a row exists | 22 | From code, not seen. Up to 22 fields per sale; counts unmatched Forms 1099-S; redirects rentals to Business property sales. |
| Sales to report yourself (Form 8949) | 'Did you sell or trade ...' = Yes | 17 | Sale rows with 'Reporting category (Form 8949 box)' (12 options A-L) and 'Adjustment code' (19 options); a constructive-sale Yes/No in every row; sub-block 'Totals from a Form 1099-B you haven't entered (rare)' with 4 amounts. |
| Employer shares sold | a Form 1099-B sale is on file | 6 | From code, not seen. Pick the sale from a list - good use of statements. |
| Loss carried over from 2025 | 'Was a capital loss carried over from 2025?' = Yes | 3 | Three amounts labelled by worksheet line; can be left blank when last year's return was done here. |
| Return of capital and liquidating distributions | gate = Yes (always open) | 7 | Rows per payer; 'Fill from your Forms 1099-DIV' button when statements have boxes 3 / 9 / 10. |
| Gains and losses from other forms | 'Any installment sale, business property sale, ...' = Yes | 24 | 4 override amounts, then Form 6781: line 4 adjustment, dealer, carryback, three election ticks, contract rows, straddle rows (8 fields each), year-end rows. |
| Less common situations | gate = Yes (always open) | 21 | Five Yes/No (nominee, collectibles / small business stock, depreciated real estate, bad personal loan, destroyed or condemned property) and four always-visible override amounts including 'AMT capital gain or loss adjustment (Form 6251 line 2k; can be negative)'. |

Counts: sections 10, questions default 1, questions all open 89, help icons 90, notes 10, words all open 1200, height default px 856, height expanded px 7117, first question y px 383

## Findings

- **[High / speed / effort S]** 'Your statements' with nothing on file asks nine Yes/No: 'Did you get a Form 1099-B or 1099-DA?', 'Have you entered it under Statements?', 'Did you get a Form 1099-DIV with capital gain distributions?', 'Have you entered it under Statements?', 'Did you get a Form 2439?', '...', 'Did you get a Schedule K-1 with capital gains?', '...', 'Have you entered every Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 you got? *'.
  - Evidence: capital-gain-loss-taxpayer.expanded.png tile 0 y 677-1200
  - Recommendation: Remove all nine. Empty state: 'No statements entered yet.' with Add buttons for the three common ones (Form 1099-B, 1099-DIV, 1099-S) and 'another form'. With statements: the linked list is enough. (S5, S8, S26)
- **[High / relevance / effort L]** 'What happened in 2026' asks seven routing questions whose answers the app mostly holds: 'Did you sell or trade stocks ...?' (a Form 1099-B is on file), 'Was any sale at a loss?' (arithmetic), 'Was a capital loss carried over from 2025?' (last year's return), 'Is there an amount in box 2b, 2c or 2d of a Form 1099-DIV?' (the statement), 'Did you get a Form 2439 ...?' (the statement), 'Any installment sale, business property sale, casualty gain, futures contracts, like-kind exchange or Schedule K-1 with capital gains?' (other screens).
  - Evidence: tile 0 y 1311-1400; tile 1 y 5-400; note: 'These decide whether Schedule D is needed.'
  - Recommendation: Derive every answer that statements, other screens or last year's return can give; keep as user ticks only: 'I sold something that is not on a broker statement' and the rare ticks. Whether Schedule D is needed is the app's business. (S5, S7, S8, S26)
- **[High / language / effort S]** Gate (38 words): 'Did you sell investments or other property, get capital gain distributions, have a capital loss carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026? *'
  - Evidence: tile 0 y 404-422; findings/incomes.md IN-14
  - Recommendation: 'Did you sell shares, funds, crypto, a home or other property in 2026 - or do you have investment losses left over from earlier years?' Open automatically when a relevant statement or a prior-year loss exists; the opportunity-fund case becomes a less-common tick. (S5, S14, S20)
- **[High / sections / effort L]** Specialist topics live on the same page as ordinary share sales: 'Futures and other section 1256 contracts, straddles (Form 6781)' with three election ticks and three repeated lists, opportunity-fund deferral rows, 'Totals from a Form 1099-B you haven't entered (rare)'.
  - Evidence: metrics expanded headings y 1820, 2910, 4307-4845; findings/incomes.md IN-7
  - Recommendation: Split: keep sales, home sales, loss carried over and fund payouts here; move futures / straddles and opportunity funds to their own screens opened from a 'Less common' tick. (S6, S10)
- **[High / language / effort M]** Each manual sale asks 'Reporting category (Form 8949 box)' with 12 options ('A - short-term, Form 1099-B with basis reported to the IRS' ... 'L - long-term digital asset, no Form 1099-DA') and 'Adjustment code' with 19 options ('B', 'C', 'D', ... 'Z').
  - Evidence: tile 1 y 1121-1160, 1308-1345; utils/capital-gain-loss-screen.ts:74-109
  - Recommendation: Ask three plain things and derive the box: 'Is it a digital asset (crypto)?', 'Did you get a Form 1099-B / 1099-DA for it?' and, if yes, 'Does the form show the cost was reported to the IRS?'; short or long term comes from the dates. Offer the five commonest adjustments in words (wrong cost on the form, wash sale, selling costs not on the form, home sale exclusion, other) with 'more' for the rest. (S14, S20, S26)
- **[Medium / relevance / effort S]** Every sale row shows 'Was it a constructive sale (a short sale against the box or a similar hedge of shares already owned)?' with Yes/No.
  - Evidence: tile 1 y 1308-1375
  - Recommendation: Move behind a row-level 'less common' link. (S6, S7)
- **[Medium / layout / effort S]** 'Less common situations' lists 15 amounts in 943 px boxes one per row, including four that are always visible ('Capital gain distributions not on an entered Form 1099-DIV or 2439', 'Other capital gain not on a statement or above', 'Other capital loss ...', 'AMT capital gain or loss adjustment (Form 6251 line 2k; can be negative)').
  - Evidence: metrics widths 943x15; findings/visual_incomes.md
  - Recommendation: Closed tick list; amounts 160 px; the AMT adjustment and the two 'other' catch-alls only under an 'adviser figures' tick. (S6, S15)
- **[High / prefill / effort M]** 'Loss carried over from 2025' asks 'Short-term loss carried over (worksheet line 8)', 'Long-term loss carried over (worksheet line 13)' and 'Loss deducted on the 2025 return (Schedule D line 21)', with the note 'Leave blank to use 2025's return figured here.' - and before that the user must answer 'Was a capital loss carried over from 2025?'.
  - Evidence: form-capital-gain-loss-taxpayer.component.ts:553-556; template carryoverFromReturn note
  - Recommendation: When last year's return is in the app or uploaded: show 'Loss brought forward from 2025: $2,300 short-term, $0 long-term - change' and ask nothing. Otherwise ask the two amounts with 'from your 2025 Schedule D' guidance. (S5, S9, S26)
- **[High / sections / effort M]** A home sale row has up to 22 fields in one grid, among them 'Owned and lived in as the main home for at least 2 of the 5 years before the sale?', 'Not filing jointly: sold within 2 years of the spouse's death, not remarried, and the joint tests were met before it?', 'Days after 2008 it was not the main home (before it was last lived in)', 'Reduced exclusion limit (leave blank to have it figured)'.
  - Evidence: utils/capital-gain-loss-screen.ts:169-211 (from code, not seen)
  - Recommendation: Guided order in three small groups: the sale (address from the Form 1099-S, dates, price, cost, improvements, selling costs) -> 'Was it your main home?' tests -> only if a test fails, the reduced-exclusion questions. End with 'Gain: $X - excluded: $Y - taxed: $Z'. (S6, S10, S11, S13)
- **[Medium / other / effort S]** 'Will you fill in Form 8997 yourself and attach it to the return? *' is a required promise that the user will prepare a form outside the app.
  - Evidence: tile 1 y 422-452
  - Recommendation: State it as information ('We do not prepare Form 8997. You must attach it yourself.') with a link; if the return cannot be filed without it, say so in the still-needed list. (S21, S24)
- **[Low / consistency / effort S]** Three names: sidebar 'Capital gain/loss', page title 'Capital gain or loss (E2E)', first section 'Capital gains and losses'; Dividend income links here as 'Capital gains and losses'.
  - Evidence: tile 0 y 196, 372; tile 1 sidebar y 977
  - Recommendation: One name everywhere: 'Sales of investments and property'. (S1, S20)
- **[Medium / accessibility / effort S]** Section intros are pale grey on white ('Add each Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 you got under Statements ...', 'Only sales that are not on an entered Form 1099-B ...'); the sub-heading 'GAIN PUT INTO AN OPPORTUNITY FUND IN 2018-2025, STILL DEFERRED' is in capitals.
  - Evidence: tile 0 y 594-612, 1343; tile 1 y 487, 515, 1012 (contrast by eye)
  - Recommendation: Standard note colour; sentence case. (S22, S14)
- **[Low / layout / effort S]** In a sale row, ticking 'Bought at different times (VARIOUS)' removes the 'Date acquired' box and leaves the tick-box alone in the third column beside 'Reporting category'; rows above and below then have different numbers of fields.
  - Evidence: tile 1 y 1121-1160
  - Recommendation: Keep 'Date bought' in place with the tick under it ('Various dates'). (S11, S19)
- **[Medium / other / effort M]** No result anywhere: after statements and manual rows the user does not see the net short-term / long-term gain or loss, the loss they can deduct this year, or the loss carried to next year.
  - Evidence: template has no totals
  - Recommendation: Result line under the statements and at the end: 'Net gain this year: $4,120 (long-term $5,000, short-term -$880)' / 'Loss used this year: $3,000 - carried to 2027: $1,400'. (S13)
- **[Low / validation / effort S]** Signed amounts explained in labels: 'Gain or loss (a negative amount for a loss)', 'Form 6781 line 4 adjustment (a negative amount for a loss)', 'AMT capital gain or loss adjustment (... can be negative)'.
  - Evidence: screen definitions lines 233, 565, 604
  - Recommendation: A Gain / Loss choice beside a positive amount. (S14, S23)
- **[Medium / sections / effort M]** 'Totals from a Form 1099-B you haven't entered (rare)' lets the user type four totals instead of entering the statement.
  - Evidence: metrics heading y 2910; findings/incomes.md
  - Recommendation: Remove from this screen; if a totals-only entry is wanted, offer it as a mode of the Form 1099-B statement ('enter totals only'). (S8, S9)

## Proposed form

1. **Your statements** - shown when: always
   - (statements on file - no question) list: Form 1099-B Fidelity - 14 sales - proceeds $38,200 - open; Form 1099-DIV Vanguard - capital gain payout $420 - open; Form 1099-S 12 Oak St - open; total line; Add buttons
   - (none on file) Did you sell shares, funds, crypto, a home or other property in 2026 - or do you have investment losses left over from earlier years? - Yes shows Add Form 1099-B / Add Form 1099-DIV / Add Form 1099-S / 'I have no statement for what I sold'
   - _Result line: 'Net gain so far: $4,120 (long-term $5,000, short-term -$880)'. Capital gain payouts in boxes 2b-2d, Form 2439 and Schedule K-1 gains are read silently._
2. **Loss left over from 2025** - shown when: last year's return (in the app or uploaded) shows a carryover - shown as a fact; otherwise behind the tick in step 6
   - (known) 'Loss brought forward from 2025: $2,300 short-term, $0 long-term - change'
   - (not known) Short-term loss left over from 2025 / Long-term loss left over from 2025
   - _Result: 'Loss used this year: $3,000 - carried to 2027: $1,400'._
3. **Home or land you sold** - shown when: a Form 1099-S is on file (one card started per form), or the user ticks 'I sold a home or land' in step 6
   - The sale: Address (from the Form 1099-S) / What was it? (main home / second home / land or investment property / rental, business or farm -> goes to Business property sales) / Date bought / Date sold / What you paid / Improvements / Selling costs
   - (main home) In the 5 years before the sale, did you own it AND live in it as your main home for at least 2 years? / Did you exclude gain on another home sale in the 2 years before? / (joint) Did your spouse also live there for 2 of the 5 years?
   - (only if a test fails) Why did you sell early? (new job, health, unforeseen event) / days lived there / date of the earlier sale
   - (less common, closed) days it was not your main home after 2008 / depreciation claimed after May 6, 1997 / value of property or services received / your share if filing separately / surviving-spouse case
   - _Result per card: 'Gain $180,000 - not taxed $180,000 - taxed $0'._
4. **Sales not on a statement** - shown when: tick 'I sold something that is not on a broker statement' or a statement needs a correction
   - What was sold
   - Is it a digital asset (crypto)?
   - Did you get a Form 1099-B / 1099-DA for it? (if yes: does it show the cost was reported to the IRS?)
   - Date bought (or 'various dates')
   - Date sold
   - What you sold it for
   - What you paid for it (cost basis)
   - Does anything about this sale need correcting? (No / cost on the form is wrong / wash sale / selling costs not on the form / more) -> amount
   - _Result per row: 'Long-term gain $1,250'. Row-level 'less common' link holds the hedge (constructive sale) questions and the opportunity-fund year-end value._
5. **Money returned by a fund or company** - shown when: a Form 1099-DIV on file has box 3, 9 or 10 (rows pre-created from the statements), or its tick in step 6
   - Per payer (amounts shown from the statement): What you paid for the shares / Date you bought them / Was this the final payout of a company closing down?
   - _Replaces the always-open card and the 'Fill from your Forms 1099-DIV' button._
6. **Anything else? (closed; tick any that apply)** - shown when: form is open
   - I sold something that is not on a broker statement
   - I sold a home or land and got no Form 1099-S
   - I have a loss left over from earlier years (when not known from last year's return)
   - I sold shares from an incentive stock option or employer shares from a retirement plan (auto-shown when a Form 3921 or a Form 1099-R with box 6 is on file)
   - Some capital gain payouts on my Form 1099-DIV belong to someone else
   - I sold collectibles or small business stock
   - I sold real estate I had claimed depreciation on (not on Business property sales)
   - A personal loan I made will never be repaid
   - Investment property was destroyed, stolen or taken by the government and I was paid for it
   - I put off a gain in an opportunity fund, or still hold one from 2018-2025 -> own screen
   - I trade futures, options on futures or straddles (Form 6781) -> own screen
   - My adviser gave me other figures (a form not entered anywhere, other gain or loss, minimum-tax adjustment)
   - _Each tick opens its block right below the list or links to its own screen. Pre-ticked when data exists._

## Label rewrites

| Current | Proposed | Why |
|---|---|---|
| Capital gain/loss / Capital gain or loss / Capital gains and losses | Sales of investments and property | One plain name; 'capital gain' in the subtitle. |
| Did you sell investments or other property, get capital gain distributions, have a capital loss carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026? * | Did you sell shares, funds, crypto, a home or other property in 2026 - or do you have investment losses left over from earlier years? | 38 words to 27, two ideas instead of four. |
| Have you entered every Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 you got? * | (remove) | Unverifiable confirmation. |
| Did you sell or trade stocks, bonds, funds, crypto, a home, land or other property? | I sold something that is not on a broker statement | The only part the app cannot see. |
| Is there an amount in box 2b, 2c or 2d of a Form 1099-DIV? | (not asked - read from the statement) | The app has the boxes. |
| Reporting category (Form 8949 box) | Three plain questions: crypto or not / got a Form 1099-B or 1099-DA for it? / does the form show the cost was reported to the IRS? | Derive A-L. |
| Adjustment code | Does anything about this sale need correcting? - No / The cost on the form is wrong / Wash sale / Selling costs not on the form / More reasons | Codes mean nothing to a non-expert. |
| Cost or other basis | What you paid for it (cost basis) | Plain first, tax term kept. |
| Proceeds (sales price) | What you sold it for | Plain. |
| Bought at different times (VARIOUS) | Bought on various dates | No shouting. |
| Short-term loss carried over (worksheet line 8) | Short-term loss left over from 2025 | Worksheet line to help. |
| Owned and lived in as the main home for at least 2 of the 5 years before the sale? | In the 5 years before the sale, did you own it AND live in it as your main home for at least 2 years? | Makes both tests explicit. |
| Unrecaptured section 1250 gain (taxed at up to 25%) | Gain from depreciation you claimed on real estate (taxed at up to 25%) | Plain; section number muted. |
| Nondividend distributions (box 3) | Return of your own money (Form 1099-DIV, box 3) | Explains the box. |
| Any installment sale, business property sale, casualty gain, futures contracts, like-kind exchange or Schedule K-1 with capital gains? | (not asked - those screens and statements feed this form) + tick 'I have a gain or loss from a form I have not entered anywhere' | Derivable. |

## Notes and help

| Current | Action | Proposed |
|---|---|---|
| Tell us about investments and other property you sold in 2026 - stocks, funds, crypto, a home or land - and capital gain distributions from funds. We use them to figure the gain or loss on Form 1040 line 7a, with Schedule D (Capital Gains and Losses) and Form 8949 (Sales and Other Dispositions of Capital Assets) when they are needed. | shorten | What you sold in 2026: shares, funds, crypto, a home or land. Most of it comes from your broker's statements. |
| Add each Form 1099-DIV, 1099-B, 1099-DA, 1099-S, 2439 and Schedule K-1 you got under Statements. We take the amounts from them, so they are not typed again here. | shorten | Empty state only: 'Add the statements your broker sent you. We take the amounts from them.' |
| These decide whether Schedule D is needed. With only capital gain distributions from funds (Form 1099-DIV box 2a) and nothing else, the total goes straight on Form 1040 line 7a. | cut |  |
| The deferral ends December 31, 2026, so this gain is taxed on this return. Add each fund investment still held (one sold this year is a sale row with code Y instead). | shorten | Gains you put off in an opportunity fund before 2026 are taxed this year. Add each investment you still hold. |
| Add a sale for each Form 1099-S (Proceeds From Real Estate Transactions), with the address on it. A main home may qualify for the home sale exclusion ($250,000; $500,000 on a joint return). A rental, business or farm property goes on Business property sales instead. | shorten | Up to $250,000 of gain on your main home is not taxed ($500,000 on a joint return). A rental, business or farm property goes on Business property sales. |
| Only sales that are not on an entered Form 1099-B or 1099-DA - a sale with no broker statement, or one that needs a correction. Each goes on Form 8949 for you. | shorten | Only for sales that are not on a statement you entered. |
| Form 1099-DIV boxes 3, 9 and 10 aren't taxed until they add up to more than the basis of the shares; the excess is a capital gain. Add one for each payer, with the basis before the distribution. | keep | Your Form 1099-DIV shows money returned to you (box 3, 9 or 10). It is taxed only if it is more than what you paid for the shares - tell us what you paid. |
| Entered statements and the Installment sales, Business property sales and like-kind exchange screens already reach Schedule D. Type an amount here only for a form not entered anywhere in this app. | keep | Only for a form you have not entered anywhere in this app. |
| From the Capital Loss Carryover Worksheet in the 2026 Schedule D instructions (lines 8 and 13). | move to help |  |
| Most people answer No to these and leave the amounts blank. | cut | (closed tick list needs no such note) |

## Hide when not relevant

| What | Hide when | The app already knows from |
|---|---|---|
| Opening question | a Form 1099-B, 1099-DA, 1099-S, 2439, a Form 1099-DIV with box 2a, a K-1 with capital gains, or a prior-year loss carryover exists | statement entries (utils/capital-gain-loss-screen.ts already gathers them); prior-year return / carryforward bridge |
| All 'Did you get a Form ...' / 'Have you entered it' / 'entered every' questions | always (remove) | statement counts |
| 'Was any sale at a loss?', box 2b/2c/2d, Form 2439, 'other forms' routing questions | always (derive) | statement boxes; installment-sales, business-property-sales, like-kind-exchanges, business-casualties forms; K-1 statements |
| Home and land sales | no Form 1099-S and no tick (already coded for the statement case) | 1099-S statements |
| Employer shares sold | no Form 1099-B sale on file (coded); further: no Form 3921 and no Form 1099-R with box 6 | statements |
| Money returned by a fund (return of capital) | no Form 1099-DIV with box 3, 9 or 10 and no tick | 1099-DIV statements (own.rocDistributions exists) |
| Joint-return and separate-return fields on a home sale | filing status does not match (joint fields off a joint return; separate-share field off a separate return; surviving-spouse test unless widowed) | filing-status form |
| Futures / straddles and opportunity-fund blocks | their tick is not set; shown automatically when a Form 1099-B has section 1256 boxes (8-11) | this form; 1099-B statements |
| Dependent copy: joint-return, employer-share and opportunity-fund items | on a child's tab unless data exists | person type |

## Ask once

| Question | Also asked on | Should live on |
|---|---|---|
| Loss carried over from last year | Prior-year carryovers (Personal) and the prior-year return import | the prior-year data; shown here read-only with 'change' |
| Nominee capital gain distributions | Dividend income nominee section (same Form 1099-DIV) | one nominee block per Form 1099-DIV covering dividends and capital gain payouts |
| Installment sale, business property sale, like-kind exchange, casualty gain | their own screens | their own screens; this form reads them |
| Sold real estate with depreciation | Business property sales (Form 4797); Rental & royalty income | Business property sales |
| Digital asset activity | Personal > Digital assets (the Form 1040 question) | derive the Form 1040 answer from Form 1099-DA / crypto sale rows here, or prefill it |
| Home sale on a joint return | family-head and spouse copies both accept the same sale | one home-sale list per return for a joint return |
| Minimum-tax capital gain adjustment | the minimum tax (Form 6251) inputs, wherever they live | the minimum tax screen |

## Fill in for the user

| Field | From | How shown |
|---|---|---|
| Statement list with counts, proceeds and net result | Forms 1099-B / 1099-DA / 1099-DIV / 1099-S / 2439 / K-1 | read-only rows with 'open' links, total and result line |
| Loss left over from 2025 | last year's return in the app or the uploaded 2025 return (Schedule D / carryover worksheet) | amounts with 'from your 2025 return - change' |
| Home sale address, sale date, price | Form 1099-S | card started per statement with those fields filled |
| Return-of-capital payer and amounts | Form 1099-DIV boxes 3, 9, 10 | rows pre-created (today behind a 'Fill from your Forms 1099-DIV' button) |
| Employer share sale and exercise | Form 1099-B sale list and Form 3921 (already offered as pick-lists) | keep the pick-lists |
| Short or long term, Form 8949 category | dates and the three plain answers | shown as a result on the row, not asked |

## Input speed

- Typical user: An investor with one broker Form 1099-B and a Form 1099-DIV, both entered, nothing else (estimate of the typical case).
- Today: Gate Yes (pre-answered in code when statements exist); 'entered every form' Yes; seven 'What happened' Yes/No; then scrolls past 'Return of capital' and 'Less common situations' (5 more Yes/No to leave nothing blank): about 9-14 clicks, 0 typed, 3-4 screens (estimate).
- After: 0 clicks, 0 typed: one window showing the statements, the net result and a closed list (estimate).
- Biggest saving: Deriving the routing answers from statements and other screens, and removing the statement confirmations.

## Quick wins

- Remove the nine statement questions; show an empty state with Add buttons.
- One name for the form in sidebar, title and section.
- Shorten the gate; auto-open when a relevant statement exists.
- Close 'Less common situations' and 'Return of capital' unless data or a statement trigger exists.
- Darken section intros; sentence-case the opportunity-fund sub-heading.
- Move the constructive-sale question behind a row-level link.
- Turn the Form 8997 question into an information line.

## Bigger changes

- Derive the 'What happened in 2026' answers from statements, other screens and last year's return.
- Replace the Form 8949 box and adjustment-code lists with plain questions.
- Guided home-sale card with a per-sale result.
- Show the loss carried over from last year's return instead of asking.
- Move futures / straddles and opportunity funds to their own screens.
- Add result lines (net gain or loss, loss used, loss carried forward).
- Merge the spouse file into the shared component; one home-sale list per joint return.

## Questions for the owner

- May the routing questions under 'What happened in 2026' be removed where the app can derive the answer (several are saved fields)?
- May 'Totals from a Form 1099-B you haven't entered' move to the Form 1099-B statement as a totals-only entry?
- Should home sales become their own sidebar item, and one list per return on a joint return?
- May the Form 8949 box be derived from plain answers, with the box letter shown only as a result?
- Is the required Form 8997 confirmation meant to block the return, or only to inform?

## Possible defects

- The gate is pre-answered Yes in code when statements exist (component line 789), but unlike Dividend income and Social Security the screen shows no 'answered because ...' line saying why (from code; the capture had no statements).
- 'Return of capital and liquidating distributions' and 'Less common situations' are open with no data and no trigger.
- H5 is used for both a sub-section title and each row title ('Fund investment 1'), and one H5 renders in capitals.
- Ticking 'Bought at different times (VARIOUS)' hides the date box and leaves the tick alone in the grid.
- A jointly owned home can be entered on both spouses' tabs (from code; backend dedupe not checked).
- Section intro text looks below contrast requirements (not measured).

## Suggestions for the standard

- A form may not ask a routing question whose answer is on a statement or another form (make S8 explicit for 'did you have X' questions).
- Never ask the user for an IRS code or box letter; ask the fact and show the code as a result.
- Maximum length rule: when a form exceeds about 3 screens fully open, split specialist topics into their own screens.
- Every income form ends with a result line (extend S13 from 'where the user would wonder' to 'always for money forms').
- Heading levels: H4 section, H5 sub-group, item-card titles are not headings of the same level.

## Tax wording to verify

- The Form 8949 category depends on whether basis was reported to the IRS, not merely on receiving a Form 1099-B; the plain questions must capture that.
- Home sale: ownership and use tests are separate 2-year tests within the 5 years; the joint $500,000 amount needs both spouses to meet the use test and neither to have used the exclusion in the prior 2 years; nonqualified use and post-May 6, 1997 depreciation reduce the exclusion - none may be dropped, only moved behind 'less common'.
- 'What you paid for it' is shorthand for cost or other basis (gifts, inheritances and reinvested dividends change it); keep 'cost basis' beside it and explain in help.
- Capital loss deduction limit ($3,000; $1,500 married filing separately) and the carryover figures come from the Capital Loss Carryover Worksheet; an automatic figure must follow that worksheet.
- Wash sale, collectibles (28%) and unrecaptured section 1250 gain (25%) labels must keep their official terms somewhere visible.
- Opportunity fund deferrals from 2018-2025 are taxed for 2026; Form 8997 is required with the return - the information line must say so plainly.

## Not checked

- Only tiles 0 and 1 of the six expanded tiles were viewed (to y = 2,800); everything below (loss carried over, return of capital, other forms, Form 6781 rows, less common situations) was read from code and metrics.
- State with statements on file (linked list, 'N entered' lines, home-sale section, employer shares) read from code only.
- Help texts in data/capital-gain-loss-help.ts not read.
- The spouse and dependent captures were compared by height only.
- Whether the backend dedupes a home sale entered on both tabs.
- The intake spec yamls/7ab-capital-gain-loss-taxpayer.yaml was not compared with the screen.

