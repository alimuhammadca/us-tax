# Language review: every user-visible text (automated sweep, 2026-12-10)

Reviewer: text sweep. Source only - nothing here was seen live. Script: `sweep/sweep.py` (extraction), `sweep/analyze.py` (counts), `sweep/build_findings.py` (this file). Data: `data/text_inventory.csv` (20,205 texts), `data/screen_inventory.csv` (356 screens), `data/flags.csv`, `data/lang_*.csv`, full number dump `data/lang_stats.md`.

Reader assumed: an ordinary US filer who is not a tax person and does not remember form numbers.

## How to read the numbers

- **Screens**: 356 component screens = 118 personal input, 52 statement, 106 tax-return preview, 80 shell / auth / account / shared. Taxpayer and spouse copies of a screen are separate components, so most personal-screen texts are counted twice; "distinct" counts remove that.
- **Statement and tax-return screens**: only the text around the frozen form is in the inventory (title, notes, toolbar, help, messages). 2,786 strings that are the forms' own printed labels or field maps were skipped, and the text inside the form markup was not collected.
- **Where a text comes from**: "markup" = written in the template; "TypeScript" = a string in the component code or a helper file, shown by a binding. For TypeScript strings the element type is inferred from the variable name and shape, so those label / note counts are approximate. Where it matters I give the markup-only figure as the safe number.
- **`{…}`** in a quote is a run-time value (a name, an amount, "you" / "your spouse").
- **Reading grade** = Flesch-Kincaid grade, computed on texts of 8+ words. Form numbers and dollar amounts push it up a little; lists of place names push it up a lot (noted where it happens).
- **Flags**: 1,235 emission sites were found in the backend Java (1,057 distinct codes); 1,140 have a literal message that could be rebuilt (string pieces joined, run-time values shown as `{…}`); 95 build the message elsewhere and were not graded.
- File references are relative to `us-tax-ui/src/app/` (UI) or `us-tax-be/src/main/java/com/ustax/` (shown as `be:`).

## The size of the reading job

| Kind | Screens | Texts | Distinct texts | Words |
|---|---|---|---|---|
| Personal input | 118 | 15,978 | 10,922 | 234,096 |
| Statement (around the form) | 52 | 599 | 301 | 5,317 |
| Tax-return preview (around the form) | 106 | 473 | 204 | 3,162 |
| Shell, auth, account, shared | 80 | 1,462 | 1,267 | 13,532 |
| Backend flag messages | - | 1,140 | 1,137 | 58,588 |

Personal screens: median 1,694 words per screen, mean 1,983, largest 7,119 (IRA income). 140,447 of the words are help-modal text (2,849 paragraphs), 38,087 are on-screen notes, hints and warnings (1,709), 33,829 are labels (all kinds, 4,904). Controls in personal-screen markup: 592 number boxes, 407 Yes/No or radio groups, 272 text boxes, 134 dropdowns, 102 dates, 61 checkboxes, 31 money boxes, 13 text areas (fields built from TypeScript row lists are not in this count). 466 sections, 330 of them gated; 2,163 conditional blocks; 1,349 help icons.

Ten wordiest personal screens (all words a user may meet, help included):

| Screen | Sidebar name | Words | of which help | Labels | Help icons | Grade of notes+help | Form-number mentions |
|---|---|---|---|---|---|---|---|
| form-ira-income-taxpayer | IRA income | 7119 | 3886 | 97 | 73 | 9.4 | 100 |
| form-pension-annuity-income-taxpayer | Pension withdrawals | 6438 | 3062 | 132 | 52 | 9.1 | 61 |
| form-business-income | Business income (Schedule C) | 6041 | 4244 | 119 | 13 | 8.2 | 145 |
| form-income-adjustments | Income adjustments | 5791 | 3649 | 93 | 6 | 9.3 | 161 |
| form-interest-income-taxpayer | Interest income | 5770 | 4059 | 63 | 55 | 9.0 | 112 |
| form-standard-deductions | Standard or itemized deductions | 5700 | 4912 | 5 | 0 | 9.5 | 170 |
| form-other-incomes-taxpayer | Other incomes | 5508 | 3728 | 126 | 11 | 8.2 | 185 |
| form-rental-income | Rental & royalty income | 5295 | 4156 | 89 | 7 | 8.9 | 88 |
| form-line16-tax | Other tax items | 4978 | 3313 | 76 | 3 | 10.1 | 236 |
| form-like-kind-exchanges | Like-kind exchanges (Form 8824) | 4709 | 2982 | 86 | 6 | 8.2 | 60 |

## A. Reading level

| Group | Distinct texts of 8+ words | Median grade | Below 6 | 6 - 8.9 | 9 - 11.9 | 12 - 15.9 | 16+ |
|---|---|---|---|---|---|---|---|
| Labels and questions | 1,496 | 8.2 | 29% | 31% | 25% | 12% | 3% |
| On-screen notes, hints, warnings | 1,600 | 8.0 | 28% | 33% | 24% | 12% | 3% |
| Help-modal paragraphs | 2,577 | 9.1 | 15% | 35% | 33% | 15% | 3% |
| Validation, status, confirmation | 185 | 5.1 | 65% | 25% | 9% | 1% | 0% |
| Backend flags - blocking | 330 | 9.9 | 7% | 30% | 41% | 20% | 3% |
| Backend flags - advisory | 804 | 9.5 | 7% | 34% | 35% | 19% | 4% |
| All | 7,329 | 8.7 | 21% | 33% | 29% | 14% | 3% |

By kind of screen (median grade): statement wrappers 6.7, shell/auth 7.6, personal 8.5, tax-return wrappers 11.2.

### L-01 Half of the reading is above the level a general public text should have
- Screen(s): all personal screens; all flag messages.
- Kind: Language | Severity: **High**
- What the user sees: the usual target for public-facing text is grade 6 to 8. 46% of all texts of 8+ words are grade 9 or higher and 17% (1,266 distinct texts) are grade 12 or higher. For help paragraphs it is 51% at 9+; for blocking flags 64% at 9+. 479 sentences are 45 words or longer. Example, one sentence, 65 words: "The resale isn't treated as a payment if it was more than 2 years after the first sale (not marketable securities), the first sale was stock sold to the issuing corporation, ..." (`data/installment-sales-help.ts:187`).
- Why it hurts: the hardest texts are the ones a user opens when already stuck (help) or blocked (flags).
- Suggested direction: set a house limit (grade 8, 25 words a sentence) and run this script as a check; split long sentences into a lead sentence plus a short list.
- Shared by: 118 personal screens; 1,140 flag messages.

### L-02 The validation and status messages are the easiest texts in the product - keep that style
- Kind: Language | Severity: Low (a strength to copy)
- What the user sees: "Select Yes or No." (`forms/form-social-security-benefits-spouse.component.ts`), "Enter employer name." (`forms/form-tip-income-taxpayer.component.ts:167`), "Saved. Still to answer: {…}." (50 screens). Median grade 5.1.
- Suggested direction: use these as the model for flags and help: short, what is missing, what to do.

### L-03 The 40 hardest texts, with a plain rewrite
Picked from the 400 highest-grade texts of 15+ words (`data/lang_hardest.csv`), leaving out flags (section G) and pure lists of place names. The rewrites are language proposals only; each needs a tax check before use.

| # | Grade | Words | Type | Where | Text today | Plain rewrite |
|---|---|---|---|---|---|---|
| 1 | 29.4 | 65 | help-text | `data/installment-sales-help.ts:187` | The resale isn't treated as a payment if it was more than 2 years after the first sale (not marketable securities), the first sale was stock sold to the issuing corporation, the resale was an involuntary conversion threatened after the first sale, it happened … | A resale by the relative does not count against you if any of these is true: it happened more than 2 years after your sale; your sale was shares sold back to the company; the property was taken or destroyed; you or the buyer died first; or the IRS agrees the sales were not to avoid tax. |
| 2 | 28.7 | 66 | help-text | `data/other-tax-items-help.ts:223` | If a deduction was taken for a gift of a fractional interest in tangible personal property and the rest wasn't given by the earlier of 10 years or death, or the charity didn't take substantial physical possession and use it for its purpose, the deduction is re … | Did you give a charity part-ownership of an object (such as art) and take a deduction? If you did not give the rest within 10 years (or before death), or the charity never took and used it, you must add the deduction back as income. You also owe interest and 10% extra tax. |
| 3 | 28.0 | 55 | help-text | `data/pension-income-help.ts:124` | An eligible retired public safety officer (law enforcement officer, firefighter, chaplain, or member of a rescue squad or ambulance crew) can exclude up to $3,000 of premiums for accident or health insurance or long-term care insurance paid from an eligible re … | Retired police officers, firefighters, chaplains and rescue or ambulance crew can leave out up to $3,000 of pension money that went to health or long-term care insurance. It counts whether the plan paid the insurer or paid you first. |
| 4 | 26.3 | 47 | help-text | `data/standard-deductions-help.ts:119` | State and local income taxes (or general sales taxes instead), real estate taxes and personal property taxes - together limited to $40,400 ($20,200 married filing separately), reduced by 30% of modified AGI over $505,000 ($252,500) but not below $10,000 ($5,00 … | State and local taxes: income tax (or sales tax), property tax on your home and on cars or boats. The most you can deduct is $40,400 ($20,200 if married filing separately). The limit shrinks if your income is over $505,000. Foreign income tax has no limit. |
| 5 | 24.7 | 42 | note | `forms/form-line16-tax.component.ts:207` | Household employment taxes, low-income housing and mortgage subsidy recapture, and the HSA and MSA taxes are figured on Household employees (Schedule H), Low-income housing credit recapture (Form 8611), Mortgage subsidy recapture (Form 8828), HSA (Form 8889) a … | Some taxes have their own screens and are added for you: household employees, housing credit pay-back, mortgage subsidy pay-back, HSA and Archer MSA. |
| 6 | 23.3 | 51 | note | `forms/form-interest-income-taxpayer.component.ts:815` | If {…} cashed Series EE or I U.S. savings bonds issued after 1989 and paid college or vocational school costs in 2026, part or all of the interest may be left out of income on Form 8815 (Exclusion of Interest From Series EE and I U.S. Savings Bonds Issued Afte … | Did you cash U.S. savings bonds (Series EE or I, bought after 1989) and pay college costs this year? Some or all of the bond interest may be tax-free. |
| 7 | 23.3 | 50 | hint | `forms/form-employment-spouse.component.ts:354` | No social security or Medicare tax is owed on this pay (under {…} of cash wages from one household employer, or a family member or student under 18), so Form 8919 (Uncollected Social Security and Medicare Tax on Wages) doesn't apply - these wages stay here, on … | No Social Security or Medicare tax is due on this pay, so nothing more is needed. These wages stay on this screen. |
| 8 | 22.6 | 41 | help-text | `data/standard-deductions-help.ts:198` | A loan taken out from December 16, 2017 to March 31, 2018 keeps the $1,000,000 limit if you had a binding written contract before December 15, 2017 to close before January 1, 2018 and bought the home before April 1, 2018. | A loan from December 16, 2017 to March 31, 2018 still gets the $1,000,000 limit if you signed the purchase contract before December 15, 2017 and bought the home before April 1, 2018. |
| 9 | 22.1 | 68 | help-text | `data/business-income-help.ts:310` | Yes if the business provides services in health, law, accounting, actuarial science, performing arts, consulting, athletics, financial or brokerage services, investing and investment management, or trading or dealing in securities or commodities - or earns fro … | Answer Yes if the business sells a professional service: health, law, accounting, consulting, performing arts, sports, financial or investment services - or earns from your name or fame. For these businesses the 20% deduction shrinks at higher incomes. |
| 10 | 22.0 | 93 | help-text | `data/social-security-help.ts:113` | "Under income tax treaties with Canada and Germany, social security benefits paid by those countries to U.S. residents are treated for U.S. income tax purposes as if they were paid under the social security legislation of the United States." Answer Yes if {…} … | Answer Yes if you lived in the U.S. and got social security from Canada or Germany. The U.S. taxes these the same way as U.S. Social Security. |
| 11 | 21.7 | 97 | help-text | `data/homebuyer-credit-help.ts:62` | No repayment is required if you (or your spouse) are or were a member of the uniformed services (Army, Navy, Air Force, Marine Corps, Coast Guard, and the commissioned corps of NOAA and the Public Health Service) or the Foreign Service, or an employee of the i … | You do not have to repay if you (or your spouse) served in the military, Foreign Service or intelligence community, and you sold or left the home because of official orders to serve far from it. |
| 12 | 21.7 | 51 | note | `utils/dependent-qualification.ts:105` | The $1,000 pilot program contribution is only for a child who can be the qualifying child of the person making the election (a son, daughter, stepchild, foster child, brother, sister, half or step brother or sister, or a descendant of one of them), so line 7 i … | The $1,000 contribution is only for your own child, stepchild, foster child, brother, sister or their children. This person is not one of those, so it is left blank. |
| 13 | 21.6 | 48 | note | `forms/form-ira-income-taxpayer.component.ts:1256` | Most people answer No to the question below — Yes only if you answered Yes to two or more of the questions in "What happened with your IRA money?" (rollover, charitable transfer, HSA transfer, other notation) OR you also have an IRA-basis situation in addition … | Most people answer No. Answer Yes only if two or more of the IRA situations above apply to you. |
| 14 | 21.5 | 92 | help-text | `data/filing-status-help.ts:104` | Answer Yes if you are legally separated under your state's law, by a written separation agreement or a decree of separate maintenance, and you didn't live in the same household as your spouse at the end of 2026. It checks the box in the Dependents section of F … | Answer Yes if a court order or written agreement says you are legally separated, and you and your spouse lived apart on December 31. This can let you claim credits that married people filing separately normally cannot. |
| 15 | 21.4 | 39 | help-text | `data/business-income-help.ts:49` | The six-digit code that best fits the main source of sales, from the "Principal Business or Professional Activity Codes" list at the end of the Schedule C instructions - for example 541430 graphic design, 531210 real estate agents, 114110 fishing. | A 6-digit code for your kind of business. Find it in the list at the end of the IRS Schedule C instructions. Examples: 541430 graphic design, 531210 real estate agent. |
| 16 | 21.2 | 31 | hint | `forms/form-other-earned-income.component.html:82` | For example 3 disability, 1 early distribution, 2 early distribution with an exception, 7 normal distribution, 8 excess returned, taxable in 2026, P excess returned, taxable in {…}, G direct rollover. | Copy the code from box 7 of your Form 1099-R (a number or letter, for example 3, 7 or G). |
| 17 | 20.8 | 39 | label | `forms/form-pension-annuity-income-taxpayer.component.ts:628` | Health insurance premiums paid from my pension — I am a retired public safety officer (police, fire, or emergency medical responder) and I want to exclude qualifying health insurance premiums from my taxable pension income (up to $3,000 per year). | I am a retired police officer, firefighter or emergency responder and my pension paid my health insurance (label); move the rest to the help text. |
| 18 | 20.7 | 72 | help-text | `data/lump-sum-help.ts:79` | A qualified lump-sum distribution is the payment, in one tax year, of the participant's entire balance (not counting deductible voluntary employee contributions and certain forfeited amounts) from all of an employer's qualified plans of one kind - pension, pro … | A lump-sum distribution is your whole balance from all of an employer's plans of one type, paid within one year. It must be paid because the person died, reached age 59 and a half, left the job, or (if self-employed) became disabled. |
| 19 | 20.0 | 73 | help-text | `data/interest-income-help.ts:438` | Modified AGI for this exclusion is figured for {…} from the return, as the Line 9 Worksheet does: adjusted gross income figured without the exclusion, with the student loan interest deduction left in, plus any foreign earned income and housing exclusion or ded … | The income limit for this tax break uses your total income before this break, plus a few amounts added back (foreign pay you left out, for example). The app works it out. |
| 20 | 19.8 | 47 | hint | `forms/form-medicaid-waiver-spouse.component.ts:526` | Most caregivers care for one person and can leave this No. Answer Yes only if your spouse cared for two or more recipients under one program — we'll then ask how many under 19 and how many 19 or older so we can apply the federal per-person caps. | Most caregivers look after one person: leave this No. Answer Yes only if your spouse cared for two or more people under the same program. |
| 21 | 19.7 | 41 | hint | `forms/form-employment-spouse.component.ts:350` | Enter these wages in the Uncollected Social Security screen (Form 8919, Uncollected Social Security and Medicare Tax on Wages) instead — wages paid on a Form 1099-NEC or 1099-MISC are reported on Form 1040, line 1g and excluded from household wages here. | This pay was reported on a Form 1099, not a W-2. Enter it on the Uncollected Social Security screen instead, not here. |
| 22 | 19.5 | 23 | help-text | `data/standard-deductions-help.ts:241` | Cash gifts to a private non-operating foundation, a veterans' organization, fraternal society or cemetery organization are limited to 30% of adjusted gross income. | Cash gifts to private foundations, veterans' groups, fraternal societies and cemetery groups: you can deduct up to 30% of your income. |
| 23 | 19.5 | 89 | help-text | `data/earned-income-credit-help.ts:156` | Married people who don't file a joint return can take the credit only with a qualifying child who lived with them in the United States for more than half of 2026, and only if they lived apart from their spouse for the last 6 months of 2026, or are legally sepa … | Married but not filing together? You can get this credit only if a qualifying child lived with you more than half the year, and you lived apart from your spouse for the last 6 months of the year (or are legally separated). |
| 24 | 19.4 | 28 | help-text | `data/alt-fuel-credit-help.ts:60` | If the property's owner is not the filer, the owner's taxpayer identification number - a social security number or an employer identification number, 9 digits (Schedule A line 2b(ii)). | If someone else owns the property, enter their 9-digit Social Security or employer number. |
| 25 | 19.2 | 23 | note | `forms/form-ira-income-taxpayer.component.ts:1050` | Converted/rolled-over Roth amounts: Total of every traditional-to-Roth conversion plus every workplace-plan-to-Roth rollover you've ever done. IRA provider statements often show "conversion basis" separately. | Total you have ever moved into a Roth IRA from a traditional IRA or a workplace plan. Your IRA statements may call this 'conversion basis'. |
| 26 | 19.2 | 25 | note | `messages/messages-dialog.component.ts:75` | The state and local tax (SALT) deduction cap is $40,400 ($20,200 if Married Filing Separately) for 2026, reduced when modified AGI is over $505,000 ($252,500). | For 2026 you can deduct up to $40,400 of state and local taxes ($20,200 if married filing separately). The limit is lower if your income is over $505,000. |
| 27 | 19.1 | 41 | help-text | `data/msa-ltc-help.ts:114` | Payments made by the day or another period (Form 1099-LTC box 1 with "Per diem" checked in box 3) from qualified long-term care contracts - issued after 1996 under section 7702B, or a state approved contract from before 1997 not materially changed. | Long-term care insurance paid by the day (box 1 of Form 1099-LTC, with 'Per diem' ticked in box 3). |
| 28 | 19.1 | 83 | help-text | `data/pension-income-help.ts:145` | The Simplified Method figures the tax-free part of each payment from the cost (after-tax money put in) and an IRS table for the age. It must be used when the annuity starting date was after November 18, 1996 and the payments are from a qualified employee plan, … | The Simplified Method works out the tax-free part of each payment from what you paid in and your age. Use it if payments began after November 18, 1996 from a workplace plan. |
| 29 | 19.0 | 45 | help-text | `data/ira-income-help.ts:489` | An amount below the minimum has a 25% tax on Form 5329 Part IX, or 10% if it is taken out and the return is filed within the correction window (generally by the end of the second year after the year it was due). {…} | If you took out less than the required minimum, you owe 25% of the shortfall. It drops to 10% if you take the missing amount within about 2 years. |
| 30 | 18.9 | 29 | label | `forms/form-capital-gain-loss-taxpayer.component.ts:477` | {…} sell investments or other property, get capital gain distributions, have a capital loss carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026? * | Did you sell investments or property in 2026, or have a loss carried over from last year? (move fund payouts and Opportunity Funds to follow-up questions) |
| 31 | 18.6 | 32 | label | `forms/form-pension-annuity-income-taxpayer.component.ts:642` | Pension started before July 1986 (older calculation method) — My pension began before mid-1986 and uses an older IRS-approved method — not the cost-basis method above — to determine the tax-free portion of each payment. | My pension started before July 1986 (label); the rest belongs in help. |
| 32 | 18.5 | 41 | help-text | `data/msa-ltc-help.ts:86` | Archer MSA money not used for medical costs is taxed, plus 20% - but not amounts paid out after the account holder died, became disabled (unable to do any substantial gainful activity, expected to last or to be fatal) or turned 65. | Archer MSA money not spent on medical costs is taxed, plus 20% extra. The 20% does not apply after the account holder turns 65, becomes disabled or dies. |
| 33 | 18.5 | 28 | other-text | `forms/form-adoption-expenses.component.html:433` | Qualified adoption expenses are reasonable and necessary expenses directly related to, and for the main purpose of, the legal adoption of an eligible child (Instructions for Form 8839). | Adoption expenses that count: reasonable costs paid mainly to adopt the child - fees, court costs, lawyer, travel. |
| 34 | 18.5 | 43 | label | `forms/form-business-property-sales.component.ts:93` | Was it sold to a related company, trust or estate that will depreciate it - a corporation or partnership you (with your family) own more than 50% of, a trust you or your spouse benefit from, or an estate where you are the executor? | Did you sell it to a company, trust or estate you control? (examples in help) |
| 35 | 18.5 | 43 | label | `forms/form-form-8379.component.ts:286` | Did (or will) the IRS use your joint refund for 2026 to pay a past-due debt owed by only one of you - federal tax, state income tax, state unemployment compensation, child or spousal support, or a federal debt such as a student loan? | Did (or will) the IRS take your joint refund to pay a debt that only one of you owes? (list of debts in help) |
| 36 | 18.2 | 38 | note | `forms/form-lump-sum-distribution.component.ts:249` | from a plan that received a rollover after 2001 from an IRA (other than a conduit IRA), a governmental section 457(b) plan or a 403(b) plan for the participant - or from another plan for the participant's surviving spouse | The plan took in rollover money after 2001 from an IRA or a government or 403(b) plan. |
| 37 | 17.8 | 34 | label | `forms/form-interest-income-spouse.component.ts:780` | In 2026, {…} received a distribution from, or {…} the grantor of or transferor to, a foreign trust (a loan of cash or marketable securities from a foreign trust generally counts as a distribution) | In 2026, did you get money from a foreign trust, or set one up or put money into one? (a loan from the trust counts) |
| 38 | 17.8 | 16 | button | `forms/form-other-incomes-spouse.component.ts:247` | Show less common amounts (Forms 2555, 8853, 8889, 5471, 8992, 461; 529, Coverdell and ABLE accounts) | Show less common amounts |
| 39 | 17.5 | 34 | label | `forms/form-income-adjustments.component.ts:304` | Do any of the less common adjustments (jury pay given to an employer, attorney fees for a discrimination claim, a foreign housing deduction, excess deductions of a closing estate or trust,...) apply to {…}? | Do any less common deductions apply? (see the list) |
| 40 | 17.7 | 18 | note | `forms/form-tax-return-8801.component.html:10` | Form 8801 is generated when a prior-year minimum tax credit carryforward is available against the current-year regular tax. | This form is filled in only if you paid alternative minimum tax in an earlier year and can now get some of it back. |

Not in the table but in the top 400: 9 option lists of counties and cities on the sales-tax screen (grade 18 to 22, up to 76 words, `forms/standard-deductions/sd-taxes.component.ts:20-37`). They are radio options; a searchable picker or a ZIP code lookup would remove them.

## B. Form numbers and IRS-speak used as if the user knows them

| Measure | Count |
|---|---|
| Form / schedule / publication references in UI texts (flags not included) | 6,638 mentions of 351 different references |
| - "Form N" | 4,651 |
| - "Schedule X" | 1,219 |
| - "Pub. N" | 373 |
| - bare number with no "Form" ("W-2", "1099-R", "K-1") | 348 |
| - Notice / Rev. Proc. | 47 |
| References that sit in labels, titles, options, buttons or sidebar items | 1,351 |
| Screen x reference pairs (first time a reference appears on a screen) | 1,709 |
| - first mention carries a title or plain name beside the number | 877 (51%) |
| Line / box / Part / column references ("line 8z", "box 12", "Part III") | 4,407 (762 in labels) |
| Law citations (section N, Reg., Rev. Proc., Notice) | 531 (113 in labels) |
| "§" character | 5 in UI texts (2 in labels); common in flags - see G |
| Citation phrases ("Instructions for ...", "Pub. ...", "Source:") | 340 help paragraphs, 71 on-screen notes, 395 help fragments |

Most used references and how often the first mention on a screen explains them:

| Reference | Mentions | In labels / titles / buttons | Screens | First mention has a title | of first mentions |
|---|---|---|---|---|---|
| Form W-2 | 443 | 106 | 47 | 19 | 46 |
| Form 1040 | 342 | 32 | 89 | 34 | 82 |
| Schedule A | 203 | 24 | 37 | 17 | 37 |
| Schedule K-1 | 181 | 53 | 38 | 14 | 38 |
| Form 1099-R | 168 | 35 | 19 | 7 | 19 |
| Form 1099-DIV | 147 | 51 | 15 | 8 | 15 |
| W-2 | 132 | 36 | 23 | 2 | 23 |
| Schedule C | 118 | 17 | 38 | 26 | 38 |
| Schedule 1 | 110 | 3 | 27 | 10 | 27 |
| Schedule D | 92 | 17 | 20 | 6 | 20 |
| Form 1099-MISC | 81 | 23 | 17 | 9 | 17 |
| Form 5329 | 81 | 11 | 11 | 8 | 11 |
| Form 4797 | 76 | 7 | 20 | 15 | 20 |
| Form 2555 | 74 | 19 | 19 | 12 | 18 |
| Schedule 3 | 72 | 3 | 32 | 8 | 28 |
| Schedule F | 71 | 15 | 24 | 8 | 24 |
| Form 1099-NEC | 67 | 16 | 13 | 6 | 12 |
| Schedule B | 62 | 6 | 13 | 6 | 13 |
| Form 4684 | 62 | 12 | 11 | 8 | 11 |
| Schedule E | 60 | 8 | 21 | 16 | 21 |
| Form 8853 | 59 | 6 | 9 | 6 | 9 |
| Schedule 2 | 57 | 3 | 21 | 3 | 20 |
| Form 1099-B | 56 | 19 | 7 | 2 | 7 |
| Form 8606 | 55 | 2 | 6 | 1 | 6 |
| Form 8582 | 54 | 13 | 12 | 10 | 12 |
| Form 1099 | 53 | 11 | 13 | 5 | 13 |
| Form 8862 | 53 | 4 | 9 | 5 | 9 |
| Form 3800 | 51 | 5 | 13 | 5 | 13 |
| Form 8889 | 51 | 5 | 9 | 4 | 9 |
| Form 4852 | 51 | 13 | 6 | 4 | 6 |
| Form 1099-INT | 50 | 8 | 10 | 5 | 10 |
| Form 1098 | 49 | 11 | 11 | 8 | 11 |

### L-04 A form number is the name of the thing in 1,351 labels, titles and buttons
- Screen(s): 100+ personal screens; every tax-return preview; sidebar.
- Kind: Language | Severity: **High**
- What the user sees: "Form 8941 - line 4h (specified credit)" (`forms/form-general-business-credit.component.ts:92`), "Form 8978 line 14" (`forms/form-line16-tax.component.ts:442`), "Amount at risk (Form 6198)" (`forms/form-business-income.component.ts:213`), "Deduct them on Schedule A" (`forms/form-foreign-tax-credit.component.ts:143`), "Treat the deduction for half of the self-employment tax from this business as a passive deduction (Form 8582)?" (`forms/form-business-income.component.ts:217`).
- Why it hurts: the owner's rule is that users will not remember form numbers. In these texts the number is not an aid, it is the meaning.
- Suggested direction: lead with the plain thing; put the number last, in grey, as a reference: "Money you could lose in this business (Form 6198)". Never start a label with a number.
- Shared by: 966 label-type texts carry a form number (771 distinct); 395 of them (320 distinct) are in markup, the rest are built in TypeScript.

### L-05 The house rule "give the form's title on first mention" is met about half the time
- Kind: Consistency | Severity: Medium
- What the user sees: done well - "Form W-2 (Wage and Tax Statement)" (`forms/form-tip-income-taxpayer.component.ts:91`), "Schedule C (Profit or Loss From Business)". Not done - Form W-2 is explained on 19 of the 46 screens that mention it, Form 1099-R on 7 of 19, Schedule D on 6 of 20, Schedule 1 on 10 of 27, Schedule 2 on 3 of 20, Form 8606 on 1 of 6. "W-2" with no "Form" at all appears 132 times on 23 screens and "K-1" 36 times.
- Why it hurts: the same form is a named thing on one screen and a bare number on the next.
- Suggested direction: one shared dictionary of form names (number, official title, 3-word plain name) used by every screen, flag and help text; the first mention on a screen renders "plain name (Form N)".
- Shared by: 832 of 1,709 first mentions.
- Caveat: the check is mechanical (a parenthesis, comma or dash with a capitalised word right after the number, or the number inside parentheses after a plain name). An official IRS title is counted as explained even when it is itself jargon ("Form 8582 (Passive Activity Loss Limitations)").

### L-06 488 labels mean nothing once the form and line references are taken out
- Kind: Language | Severity: **High**
- What the user sees (2 or fewer plain content words left): "Utilities (line 21)", "Casualty losses (line 29)" (`forms/form-home-office-actual.component.ts:60`, `:53`), "Line 4b — projected taxable" (`forms/form-ira-income-taxpayer.component.ts:89`), "Line 5a — gross distributed" (`forms/form-pension-annuity-income-spouse.component.ts:207`), "Form 8845 - line 2c", "Form 3468, Part IV - line 1o" (`forms/form-general-business-credit.component.ts:63`, `:43`), "Taxes paid (lines 5-7)" (`forms/standard-deductions/sd-taxes.component.ts:53`), "Form W-2 box 12, code T total" (`forms/form-adoption-expenses.component.html:743`), "{…} of the Part I questions" (`forms/form-lump-sum-distribution.component.ts:581`).
- Why it hurts: a line number is the developer's map of the IRS form. The user has no IRS form in front of them on an input screen.
- Suggested direction: keep line numbers out of labels and section titles; if wanted for power users, show them in help or behind a "show line numbers" switch. 75 section titles and 117 help titles also carry a line or form reference.
- Shared by: 488 distinct labels (138 in markup; full list `data/lang_labels_depend_on_ref.csv`). The list includes some list-row captions built in code such as "Form 1099-G, {…}".

### L-07 Help text cites its sources to the user
- Kind: Language / Trust | Severity: Medium
- What the user sees: "Source: Form 1040 instructions, line 1c; Pub. 531, Reporting Tip Income." (`data/tips-help.ts`); "Instructions for Form 6765: \"A partner or S corporation shareholder can't be treated as an eligible small business unless ...\"" (86 words, shown on screen, `data/own-business-credit-config.ts:185`); "Qualified adoption expenses are reasonable and necessary expenses directly related to, and for the main purpose of, the legal adoption of an eligible child (Instructions for Form 8839)." (`forms/form-adoption-expenses.component.html:433`).
- Why it hurts: citations are for the reviewer, not the filer; they add form numbers and length (340 help paragraphs and 71 on-screen notes carry one). Quoting the instructions verbatim imports IRS reading level into the product.
- Suggested direction: keep sources in a collapsed "Where this comes from" line at the end of help, never in on-screen notes, never as the note itself.
- Shared by: 411 help paragraphs and notes; 86 help paragraphs end with a "Source:" line.

### L-08 Law citations in labels
- Kind: Language | Severity: Medium
- What the user sees: "Net section 481(a) adjustment on Form 3115 (negative if it lowers income)" (`forms/form-business-income.component.ts:137`), "Cost-sharing payments excluded from income (section 126)" (`forms/form-business-property-sales.component.ts:119`), "Building or other real property (section 1250)" (`forms/form-business-casualties.component.ts:55`), "Section 1256 contracts (Form 6781)" (`utils/capital-gain-loss-screen.ts:317`).
- Suggested direction: name the thing ("futures and index options"), cite the section in help.
- Shared by: 113 label-type texts (100 distinct; 17 in markup).

## C. Jargon glossary

109 tax terms were tracked with patterns (`sweep/textlib.py`). Totals: 12,585 hits in UI texts, 2,627 of them in labels, titles, options and buttons, and 3,693 in flag messages. There is no glossary in the product; the only explanation of a term is the help modal of the one field where it happens to be explained.

### L-09 Tax terms are used in labels without a plain meaning beside them
- Screen(s): see table (column "screens with it in a label").
- Kind: Language | Severity: **High**
- What the user sees: "Basis and depreciation" (`forms/form-business-casualties.component.ts:145`), "Interest received as a nominee" (`forms/form-child-interest-dividends.component.ts:222`), "Yes - a business or farm with material participation" (`forms/form-business-casualties.component.ts:71`), "Substantiated unreported tips (if lower than allocated) *" (`forms/form-tip-income-spouse.component.ts:260`), "Net section 1231 losses of {…}-{…} on returns not prepared here, not yet recaptured" (`forms/form-business-property-sales.component.ts:280`).
- Good examples that already do it right: "Did you ever contribute to a traditional IRA without taking a tax deduction for it? (the IRS calls this a \"nondeductible\" contribution ...)" (`forms/form-ira-income-taxpayer.component.ts:631`); "Was this provider {…} household employee (for example, a nanny paid directly)?" (`forms/form-childcare-expenses.component.html:384`).
- Suggested direction: plain words first, the IRS term in parentheses once; one glossary shared by labels, help and flags (hover or tap on the term). Proposals in the table.
- Shared by: 2,627 label hits; the 20 most used terms each appear in labels on 10 to 33 screens.

| Term | In labels | All UI texts | Screens | Screens with it in a label | In flags | Plain one-line definition (proposal) | Example label today |
|---|---|---|---|---|---|---|---|
| IRA: traditional / Roth / SEP / SIMPLE | 253 | 858 | 33 | 14 | 148 | Retirement accounts. Traditional: tax later. Roth: tax now, tax-free later. SEP/SIMPLE: small-business plans. | Share of your pensions and annuities that is community income (%) - not IRAs `forms/form-filing-status-taxpayer.component.ts:267` |
| distribution | 142 | 542 | 49 | 27 | 134 | Money taken out of a retirement account, HSA, trust or company (a withdrawal or payout). | Return of capital and liquidating distributions `forms/form-capital-gain-loss-spouse.component.ts:291` |
| basis / cost basis | 78 | 343 | 38 | 20 | 101 | What you paid for something (plus improvements, minus depreciation). Used to work out gain or loss. | Cost basis of the whole property, before depreciation `forms/form-business-casualties.component.ts:146` |
| 1099 (bare) | 78 | 211 | 41 | 19 | 76 | A family of forms reporting income that is not wages. Name the specific one and say what it reports. | Tips in {…} own business, on a Form 1099-NEC, 1099-MISC or 1099-K not entered `forms/form-additional-deductions.component.html:119` |
| partnership / S corporation / pass-through | 77 | 290 | 45 | 18 | 55 | A business that does not pay tax itself; owners report their share (on Schedule K-1). | Interest deducted on Schedule E (rental, royalty, partnership, S corporation) `forms/form-additional-deductions.component.html:248` |
| payer / payee / recipient / issuer | 68 | 232 | 46 | 22 | 40 | Payer/issuer: who paid you or sent the form. Recipient/payee: you. | Owner's TIN, if not the filer `forms/form-alt-fuel-credit.component.ts:139` |
| custodian / trustee / beneficiary / fiduciary | 68 | 272 | 53 | 32 | 59 | Custodian/trustee: the bank or firm holding an account. Beneficiary: who gets it. Decedent: the person who died. | Yes - a rental meeting the real estate professional 500-hour safe harbor `forms/form-business-casualties.component.ts:72` |
| carryforward / carryover / carryback | 60 | 284 | 47 | 25 | 87 | An unused loss, deduction or credit from one year that you may use in another year. | Credit carried forward from prior years `forms/form-adoption-expenses.component.html:661` |
| married filing separately / jointly | 60 | 447 | 83 | 23 | 92 | Spouses file one return together (jointly) or one each (separately). | Your separate return: `components/app.topbar.ts:360` |
| Schedule K-1 | 58 | 218 | 38 | 21 | 83 | The form a partnership, S corporation, estate or trust sends you showing your share of its income. | Schedule K-1 with capital gains `forms/form-capital-gain-loss-spouse.component.ts:488` |
| dependent | 53 | 305 | 49 | 21 | 129 | A child or relative you support and can list on your return. | Your dependent's own return: `components/app.topbar.ts:361` |
| box 12 / box 14 codes | 52 | 313 | 48 | 16 | 141 | Small coded boxes on Form W-2 for special items (retirement, health, etc.). | Of the {…} code TP tips from {…}, the part received in the tipped occupation(s) `forms/form-additional-deductions.component.html:66` |
| short-term / long-term | 50 | 139 | 24 | 11 | 43 | Owned one year or less (short-term) or more than one year (long-term); long-term gains are taxed less. | Short-term proceeds (box 1d) `forms/form-capital-gain-loss-spouse.component.ts:523` |
| capital gain / loss | 49 | 174 | 27 | 12 | 50 | The profit or loss when you sell something you own, such as shares or property. | Capital gains and losses `forms/form-capital-gain-loss-spouse.component.ts:111` |
| ITIN / ATIN / TIN / EIN / PIN | 49 | 218 | 56 | 33 | 22 | Tax ID numbers: TIN = any tax ID; ITIN = for people without an SSN; ATIN = for a child being adopted; EIN = an employer or business; IP PIN = 6-digit identity-theft code from the IRS. | Identifying number (SSN, ATIN or ITIN) `forms/form-adoption-expenses.component.html:258` |
| depreciation / amortization | 46 | 269 | 31 | 17 | 71 | Deducting the cost of equipment or property a little each year instead of all at once. | Basis and depreciation `forms/form-business-casualties.component.ts:145` |
| earned income / unearned income | 46 | 198 | 43 | 17 | 51 | Earned: pay from working. Unearned: interest, dividends, gains and similar. | {…} a full-time student or disabled during part of 2026 with little or no earned income? `forms/form-childcare-expenses.component.html:488` |
| rollover | 45 | 171 | 13 | 10 | 18 | Moving money from one retirement account to another without paying tax. | Rolled over into another HSA within 60 days `forms/form-hsa.component.ts:104` |
| HSA / MSA / FSA / HDHP | 44 | 188 | 14 | 11 | 83 | Tax-favoured accounts for medical costs, and the kind of health plan needed to have one. | Did anyone put money into {…} HSA for 2026, or did it pay anything out in 2026? * `forms/form-hsa.component.ts:141` |
| election / elect | 40 | 242 | 52 | 25 | 101 | A formal choice the tax law lets you make (usually cannot be undone). | With election (Yes) `components/eic-comparison-panel.component.ts:75` |
| withholding / withheld | 37 | 167 | 38 | 14 | 32 | Tax already taken out of your pay or other income and sent to the IRS for you. | Federal income tax withheld on those wages (the estate's share of Form W-2, box 2) `forms/form-employment-spouse.component.ts:542` |
| self-employed / sole proprietor | 37 | 200 | 38 | 20 | 52 | You work for yourself rather than as an employee. | Treat the deduction for half of the self-employment tax from this business as a passive de … `forms/form-business-income.component.ts:217` |
| figure / figured (IRS verb) | 37 | 547 | 92 | 25 | 183 | IRS word for "work out" or "calculate". | Did the way quantities, costs or values were figured change during the year? `forms/form-business-income.component.ts:179` |
| W-2 (bare) | 36 | 132 | 23 | 9 | 74 | The yearly wage statement from your employer. | W-2 box 12 code II (leave blank if the W-2 doesn't show this code) `forms/form-medicaid-waiver-spouse.component.ts:363` |
| conversion (Roth) | 33 | 114 | 16 | 6 | 15 | Moving money from a traditional IRA to a Roth IRA; the amount moved is usually taxed. | c - The resale was an involuntary conversion threatened after the first sale `forms/form-installment-sales.component.ts:70` |
| unrecaptured section 1250 / 28% rate gain / section 1231 / 1245 | 33 | 104 | 13 | 8 | 23 | Special categories of gain on real estate, business property, collectibles or small-business shares, taxed at their own rates. | Building or other real property (section 1250) `forms/form-business-casualties.component.ts:55` |
| adjustment (to income) | 31 | 133 | 39 | 12 | 42 | A deduction you get even if you do not itemize (for example student loan interest). | Net section 481(a) adjustment on Form 3115 (negative if it lowers income) `forms/form-business-income.component.ts:137` |
| annuity / pension | 31 | 156 | 25 | 12 | 50 | A stream of regular payments, usually in retirement. | Nontaxable veterans' and other pensions, annuities or disability benefits `forms/form-elderly-disabled-credit.component.ts:174` |
| passive (activity / loss / income) | 30 | 180 | 22 | 17 | 76 | A business or rental you own but do not work in regularly. Its losses can usually offset only other passive income. | No - investment, a passive rental, or other `forms/form-business-casualties.component.ts:70` |
| excise / additional tax / penalty | 29 | 166 | 37 | 9 | 40 | An extra tax charged when a rule is broken (for example taking retirement money out early). | {…} figures for {…}'s underpayment penalty (Form 2210) `forms/form-dependent.component.ts:362` |
| qualifying child / relative / person | 26 | 145 | 24 | 13 | 29 | A person who meets the IRS tests (relationship, age, where they lived, support) for a tax break. | Was {…} home the main home of the qualifying person for more than half of 2026, AND Did yo … `forms/form-childcare-expenses.component.html:59` |
| SSN | 26 | 170 | 60 | 21 | 32 | Social Security number. | Identifying number (SSN, ATIN or ITIN) `forms/form-adoption-expenses.component.html:258` |
| prior year / tax year / taxable year | 26 | 47 | 20 | 7 | 39 | Last year / the year the return is for. | Prior-year minimum tax credit `forms/form-prior-year-carryovers.component.ts:188` |
| allocate / allocation / apportion | 25 | 82 | 27 | 12 | 38 | Splitting an amount between people, uses or periods. | Total allocated `forms/form-adoption-expenses.component.html:737` |
| gross income / gross proceeds / gross receipts | 23 | 140 | 48 | 14 | 40 | The full amount before anything is subtracted. | Gross receipts or sales `forms/form-business-income.component.ts:128` |
| exclusion / excludable | 23 | 155 | 34 | 13 | 78 | Income the law lets you leave off your return. | Cost-sharing payments excluded from income (section 126) `forms/form-business-property-sales.component.ts:119` |
| filing status | 22 | 88 | 31 | 9 | 37 | The category you file under: single, married filing jointly, married filing separately, head of household, or qualifying surviving spouse. | {…} filing status `forms/form-farm-income-averaging.component.ts:64` |
| tax-exempt interest | 22 | 82 | 19 | 9 | 6 | Interest (usually from state or city bonds) that is not taxed federally. | Tax-exempt interest (line 1b) `forms/form-child-interest-dividends.component.ts:215` |
| accrued interest / market discount / bond premium | 20 | 73 | 15 | 6 | 14 | Bond details from Form 1099-INT/OID that adjust how much interest is taxed. | Paid or accrued `forms/form-foreign-tax-credit.component.ts:176` |
| recapture | 19 | 128 | 15 | 10 | 43 | Paying back part of a tax break you got in an earlier year. | Net section 1231 losses of {…}-{…} on returns not prepared here, not yet recaptured `forms/form-business-property-sales.component.ts:280` |
| itemize / itemized deductions | 19 | 163 | 45 | 12 | 68 | Listing your real deductible expenses (mortgage interest, state taxes, gifts) instead of taking the flat standard deduction. | Itemized deductions `forms/form-kiddie-income-taxpayer.component.ts:105` |
| AMT / alternative minimum tax | 19 | 90 | 17 | 9 | 15 | A second way of figuring tax that applies to some people with certain deductions or income; you pay the higher result. | AMT depreciation, if different - optional `forms/form-business-property-sales.component.ts:114` |
| household employee | 19 | 57 | 8 | 6 | 6 | Someone you pay to work in your home (nanny, cleaner, carer). | Was this provider {…} household employee (for example, a nanny paid directly)? `forms/form-childcare-expenses.component.html:384` |
| casualty / theft loss | 18 | 82 | 22 | 9 | 36 | Loss from a sudden event such as a fire, storm or theft. | Business casualties and thefts `forms/form-business-casualties.component.ts:192` |
| taxable income | 18 | 83 | 26 | 10 | 18 | Income left after deductions; the amount your tax is figured on. | {…} taxable income, or the Schedule J line named in the help (line {…}) - negative if the … `forms/form-farm-income-averaging.component.ts:66` |
| compute / computed / recompute | 18 | 228 | 109 | 8 | 41 | Calculate. | Your return was not computed `components/app.topbar.ts:313` |
| qualified dividends | 17 | 60 | 9 | 6 | 6 | Dividends taxed at the lower capital-gain rates (box 1b of Form 1099-DIV). | Of them, qualified dividends (line 2b) `forms/form-child-interest-dividends.component.ts:218` |
| OID / original issue discount | 17 | 64 | 7 | 5 | 17 | Interest built into a bond bought for less than its face value; taxed each year as it grows. | Form 1099-OID `forms/form-child-interest-dividends.component.ts:371` |
| PFIC / CFC / GILTI / NCTI | 17 | 71 | 4 | 3 | 5 | Special rules for US owners of foreign companies or foreign funds. | {…} copies of Other tax items report{…} a PFIC `forms/form-form-8938.component.ts:486` |
| worksheet | 17 | 185 | 46 | 8 | 52 | An IRS step-by-step calculation that is not filed with the return. | Of that carryforward, how much came from each year? (from last year's carryforward workshe … `forms/form-adoption-expenses.component.html:675` |
| listed property / placed in service / convention / recovery period | 17 | 99 | 19 | 10 | 26 | Depreciation details: when you started using an asset and over how many years it is written off. | Date the facility was placed in service `forms/form-advanced-manufacturing-credit.component.ts:103` |
| disallowed / disallowance / suspended | 16 | 52 | 18 | 6 | 31 | Not allowed this year (sometimes saved for a later year). | Credits disallowed before (line 2) `forms/form-form8862.component.ts:109` |
| digital asset | 16 | 48 | 8 | 6 | 5 | Cryptocurrency, stablecoins, NFTs. | Digital assets `forms/form-digital-assets-taxpayer.component.ts:42` |
| RMD / required minimum distribution | 15 | 28 | 6 | 5 | 6 | The least you must withdraw from a retirement account each year once you reach a set age. | Required minimum distribution `forms/form-ira-income-spouse.component.ts:1212` |
| head of household | 15 | 59 | 21 | 9 | 13 | Filing status for an unmarried person who pays more than half the cost of a home for a child or relative. | Head of household `forms/form-farm-income-averaging.component.ts:41` |
| EIC / EITC / earned income credit | 15 | 85 | 22 | 9 | 22 | A credit for people who work and have low to moderate income. | Count {…} nontaxable combat pay as earned income for the earned income credit? `forms/form-combat-pay-spouse.component.ts:98` |
| AOTC / LLC education credits | 15 | 57 | 16 | 8 | 9 | Two credits for college costs. | Is it a qualified joint venture (only the two spouses own and run it, not through an LLC)? `forms/form-business-income.component.ts:223` |
| foreign earned income exclusion | 14 | 75 | 17 | 8 | 19 | If you live and work abroad you may leave part of that pay out of your US income. | Bona fide resident of Puerto Rico `forms/form-ctc-actc-screening.component.ts:114` |
| material participation | 14 | 71 | 13 | 9 | 33 | Working in the business regularly and substantially (not just investing in it). | Yes - a business or farm with material participation `forms/form-business-casualties.component.ts:71` |
| section 179 | 13 | 60 | 14 | 8 | 13 | A choice to deduct the full cost of business equipment in the year you start using it. | Depreciation allowed or allowable, including section 179 and bonus `forms/form-business-casualties.component.ts:147` |
| disposition / dispose | 13 | 90 | 25 | 8 | 19 | Selling, giving away or otherwise getting rid of something. | {…} sell, trade or otherwise dispose of business, farm or rental property in 2026? * `forms/form-business-property-sales.component.ts:175` |
| proceeds | 13 | 53 | 21 | 9 | 26 | The money you received from a sale. | Short-term proceeds (box 1d) `forms/form-capital-gain-loss-spouse.component.ts:523` |
| estimated tax | 12 | 60 | 15 | 8 | 8 | Tax you pay yourself during the year (usually four payments) on income with no tax taken out. | If you paid 2026 estimated tax jointly with a spouse you divorced in 2026: their SSN `forms/form-estimated-tax-payments.component.ts:178` |
| self-employment tax / SE | 12 | 115 | 26 | 7 | 42 | Social Security and Medicare tax you pay yourself on business profit. | Treat the deduction for half of the self-employment tax from this business as a passive de … `forms/form-business-income.component.ts:217` |
| at-risk | 12 | 73 | 11 | 6 | 19 | The amount of your own money you could actually lose in a business; losses above it are not allowed yet. | Is all of {…} investment in this business at risk? `forms/form-business-income.component.ts:212` |
| installment sale | 12 | 44 | 11 | 6 | 32 | A sale where you are paid over more than one year and report the gain as you are paid. | Any installment sale, business property sale, casualty gain, futures contracts, like-kind … `forms/form-capital-gain-loss-spouse.component.ts:511` |
| excess contribution | 12 | 39 | 11 | 5 | 11 | Money put into an account above the legal limit (or credit paid above what you were due). | Was any excess contribution paid back, with its earnings, by the due date of the 2026 retu … `forms/form-hsa.component.ts:76` |
| premium tax credit / APTC / Marketplace | 11 | 49 | 12 | 6 | 40 | Help paying for health insurance bought through HealthCare.gov or a state exchange. | Marketplace coverage `forms/form-premium-tax-credit.component.ts:77` |
| community property | 11 | 59 | 9 | 2 | 7 | In nine states, most income earned during marriage belongs half to each spouse. | Do you and your spouse live in a community property state (AZ, CA, ID, LA, NV, NM, TX, WA, … `forms/form-filing-status-taxpayer.component.ts:234` |
| ordinary dividends / ordinary income | 10 | 83 | 21 | 7 | 21 | Income taxed at the normal rates. | Ordinary dividends (line 2a) `forms/form-child-interest-dividends.component.ts:217` |
| NOL / net operating loss | 10 | 31 | 9 | 6 | 8 | A business loss bigger than your other income; the unused part can reduce tax in later years. | Net operating loss deduction (line 10) `forms/form-form-8990.component.ts:35` |
| attach / attachment / statement (IRS sense) | 10 | 146 | 49 | 10 | 94 | A page that must be sent with the return. | Other (attach an explanation) `forms/form-business-income.component.ts:178` |
| foreign tax credit | 9 | 33 | 14 | 6 | 21 | A credit for income tax you paid to another country on the same income. | {…} choose to exclude the foreign earned income (instead of keeping it taxable and claimin … `forms/form-foreign-earned-income.component.ts:130` |
| fair market value / FMV | 9 | 26 | 15 | 6 | 11 | The price it would sell for today. | Fair market value just before `forms/form-business-casualties.component.ts:154` |
| simplified method / general rule | 9 | 43 | 8 | 5 | 28 | Two IRS ways to work out the tax-free part of a pension payment. | Simplified method ($5 a square foot, up to 300 square feet) `forms/form-business-income.component.ts:193` |
| cost of goods sold / inventory | 9 | 33 | 8 | 4 | 4 | What the goods you sold cost you. | Cost of goods sold `forms/form-business-income.component.ts:175` |
| nondeductible / deductible | 9 | 38 | 6 | 3 | 10 | Cannot be subtracted from income. | Did your spouse ever contribute to a traditional IRA without taking a tax deduction for it … `forms/form-ira-income-spouse.component.ts:595` |
| AGI / adjusted gross income | 8 | 93 | 35 | 6 | 32 | Your total income minus a few specific deductions (Form 1040 line 11). Many limits are based on it. | {…} adjusted gross income ({…} Form 1040 (U.S. Individual Income Tax Return), line 11a) `forms/form-childcare-expenses.component.html:646` |
| recharacterization | 8 | 20 | 3 | 2 | 4 | Changing an IRA contribution from one type (traditional/Roth) to the other after you made it. | If a contribution was recharacterized, which way did it move? `forms/form-ira-income-spouse.component.ts:680` |
| resident / nonresident alien | 8 | 58 | 21 | 7 | 5 | Whether the IRS treats a non-citizen as living in the US for tax purposes. | Was your spouse a nonresident alien at any time in 2026? * `forms/form-filing-status-taxpayer.component.ts:174` |
| like-kind exchange | 8 | 42 | 8 | 4 | 54 | Swapping one investment or business property for another and putting off the tax on the gain. | Any installment sale, business property sale, casualty gain, futures contracts, like-kind … `forms/form-capital-gain-loss-spouse.component.ts:511` |
| QBI / qualified business income | 7 | 34 | 11 | 5 | 25 | The profit from your own business or pass-through business that can get a 20% deduction. | Is this farm rental a trade or business for the qualified business income deduction? `forms/form-farm-rental.component.ts:101` |
| MFJ / MFS / HOH / QSS abbreviations | 7 | 16 | 6 | 3 | 0 | Short for married filing jointly / married filing separately / head of household / qualifying surviving spouse. Spell out. | File as married filing separately (MFS)? `components/persistent-mfs-toggle-panel.component.ts:35` |
| treaty | 7 | 51 | 7 | 4 | 16 | An agreement between the US and another country that can change how income is taxed. | Certain income re-sourced by treaty `forms/form-foreign-tax-credit.component.ts:44` |
| lump-sum distribution / election | 7 | 42 | 12 | 4 | 20 | A whole retirement balance or back-payment paid in one go. | Lump-sum distributions `forms/form-foreign-tax-credit.component.ts:45` |
| per diem / de minimis | 7 | 48 | 13 | 4 | 9 | Latin terms: per day / too small to count / genuine. | Was the de minimis election made to take it all in the year of change (under $50,000)? `forms/form-business-income.component.ts:141` |
| nominee | 6 | 29 | 7 | 4 | 2 | Someone who received income in their name that really belongs to another person. | Interest received as a nominee `forms/form-child-interest-dividends.component.ts:222` |
| safe harbor | 6 | 25 | 11 | 6 | 9 | A simple rule that, if you meet it, protects you from a penalty. | Yes - a rental meeting the real estate professional 500-hour safe harbor `forms/form-business-casualties.component.ts:72` |
| credit: refundable / nonrefundable | 5 | 39 | 16 | 3 | 4 | A refundable credit can be paid to you as a refund; a nonrefundable one can only bring your tax down to zero. | The refundable part `forms/form-education-credits.component.ts:370` |
| third party designee | 5 | 17 | 3 | 2 | 0 | A person you allow the IRS to talk to about this return. | Third party designee `forms/form-third-party-designee.component.ts:34` |
| standard deduction | 4 | 52 | 23 | 3 | 22 | A flat amount everyone may subtract from income without listing expenses. | Add the qualified disaster loss to the standard deduction if it is larger than itemizing? `forms/standard-deductions/sd-casualty.component.ts:58` |
| CTC / ACTC / ODC | 4 | 78 | 15 | 3 | 14 | Credits for children and other dependents. | Child tax credit and credit for other dependents (Part III) `forms/form-form8862.component.ts:192` |
| substantiate / substantiation | 4 | 8 | 2 | 2 | 5 | Having records that prove an amount. | Substantiated unreported tips (if lower than allocated) * `forms/form-tip-income-spouse.component.ts:260` |
| injured spouse / innocent spouse | 4 | 29 | 4 | 2 | 8 | Injured spouse: your share of a joint refund is protected from the other spouse's debts. | Injured spouse claim `forms/form-form-8379.component.ts:71` |
| underpayment penalty | 4 | 23 | 7 | 3 | 6 | A charge for not paying enough tax during the year. | {…} figures for {…}'s underpayment penalty (Form 2210) `forms/form-dependent.component.ts:362` |
| NIIT / net investment income tax | 3 | 23 | 12 | 3 | 14 | An extra 3.8% tax on investment income for higher earners. | Borrower's 2026 net investment income `forms/form-interest-income-spouse.component.ts:297` |
| statutory employee | 3 | 8 | 3 | 2 | 3 | A worker treated as an employee for Social Security but who reports pay as business income (box 13 of Form W-2). | Is this income from a Form W-2 with "Statutory employee" checked in box 13? `forms/form-business-income.component.ts:121` |
| kiddie tax | 3 | 7 | 4 | 2 | 2 | A rule that taxes a child's investment income above a set amount at the parent's rate. | Kiddie tax `forms/form-kiddie-income-taxpayer.component.ts:66` |
| wash sale | 2 | 6 | 2 | 1 | 0 | Selling at a loss and buying the same investment again within 30 days; the loss is not allowed yet. | L - nondeductible loss (other than a wash sale) `utils/capital-gain-loss-screen.ts:97` |
| phaseout / threshold / limitation | 2 | 38 | 21 | 2 | 12 | An income level above which a tax break shrinks or stops. |  |
| attributable / pursuant / thereof (legalese) | 2 | 18 | 10 | 2 | 3 | Legal phrasing. Say "from", "under", "of it", "instead of". | Payments in lieu of dividends (shares lent out) `forms/form-dividend-income-spouse.component.ts:531` |
| accrual / cash method | 2 | 24 | 5 | 2 | 2 | How a business records income: when earned (accrual) or when paid (cash). | {…} change this business's accounting method (Form 3115) in 2026 or the 3 years before? `forms/form-business-income.component.ts:135` |
| imputed / constructive / deemed | 2 | 6 | 5 | 2 | 11 | Treated by law as if it happened, even though it did not literally. | Or: the deemed-paid foreign tax credit (Form 1118) `forms/form-line16-tax.component.ts:93` |
| MAGI / modified AGI | 1 | 33 | 14 | 1 | 16 | Your AGI with a few items added back; each tax break has its own version. The app works it out. | Modified AGI `forms/form-premium-tax-credit.component.ts:162` |
| QCD / qualified charitable distribution | 1 | 29 | 3 | 1 | 19 | A gift sent straight from your IRA to a charity (age 70½ or older); it is not taxed. | Of your spouse's QCD total, how much came from an inherited IRA? `forms/form-ira-income-spouse.component.ts:402` |
| excess business loss | 1 | 5 | 4 | 1 | 1 | A yearly cap on how much business loss can offset other income. | Excess business loss added back, Form 461 (line 8p) `utils/other-incomes-screen.ts:162` |
| direct deposit / routing number | 1 | 5 | 1 | 1 | 0 | Your bank's 9-digit number, printed on a cheque. | Routing number `forms/form-refund-and-amount-owed.component.ts:342` |
| refigure / reportable / includible | 1 | 24 | 14 | 1 | 6 | IRS words: work out again / must be reported / counts as income. |  |

Pattern limits: "LLC" counts both the lifetime learning credit and limited liability companies; "estate" also matches "real estate"; "conversion" also matches "involuntary conversion"; "election" excludes "election campaign". Counts are occurrences, taxpayer and spouse copies both counted.

### L-10 Abbreviations appear before they are spelled out
- Kind: Language | Severity: Medium
- What the user sees: "File as married filing separately (MFS)?" then "MFS produces two separate returns ..." (`components/persistent-mfs-toggle-panel.component.ts:35-37`); "Modified AGI" (`forms/form-premium-tax-credit.component.ts:162`); "Of your spouse's QCD total, how much came from an inherited IRA?" (`forms/form-ira-income-spouse.component.ts:402`); "Owner's TIN, if not the filer" (`forms/form-alt-fuel-credit.component.ts:139`); "AMT depreciation, if different - optional" (`forms/form-business-property-sales.component.ts:114`); "Identifying number (SSN, ATIN or ITIN)" (`forms/form-adoption-expenses.component.html:258`); "The state and local tax (SALT) deduction cap ..." (`messages/messages-dialog.component.ts:75`); sidebar "Archer MSA / LTC (Form 8853)", "Child's int. & dividends".
- Counts in labels: IRA family 253, HSA / MSA 44, ITIN / ATIN / TIN / EIN / PIN 53, SSN 28, AMT 19, EIC 15, AGI 8, MFS / MFJ / HOH 7, QBI 7, NOL 10, FMV 9, PFIC / CFC 17, OID 17, RMD 15.
- Suggested direction: spell out on every screen's first use; never in a sidebar name.

## D. Different words for the same thing

Counts are occurrences in UI texts (labels/buttons in brackets) and in flag messages.

| Concept | Words in use (UI mentions [in labels/buttons]; flags) | Recommended single term |
|---|---|---|
| The main filer | "you / your" 3,781 [648]; flags 1,219 - "Family Head" 68 [19] on 25 screens; flags 2 - "taxpayer" 53 [3] on 31 screens; flags 26 - "filer" 10; flags 2 - "primary" 1 - "the participant / the owner / the holder" 71 [13] | "you" in all text; the person's first name on tabs and in titles. Drop "Family Head" and "taxpayer" from user text. |
| The spouse | "spouse" 1,214 [359] - "partner" 75 [12] (these are business partners and registered domestic partners, e.g. "Your partner's SSN") - "her / his / he / she" 23, in worked examples only | "your spouse" (or the first name). Keep "partner" for business partners only and say "business partner"; "domestic partner" in full. |
| A tax paper the user received | "statement" 785 [141]; flags 174 - "form" 4,903 [1,084]; flags 1,707 - "document" 32; flags 14 - "entry / entries" 56 [17]; flags 40 - "copy" 45 - "slip" 6 | "tax form you received" in prose, the form's plain name in labels. Do not call it a "statement": on IRS forms "statement" also means a page you attach (146 uses of "attach"). |
| A screen of the app | "screen" 256; flags 231 - "form" (e.g. 'Open the "Dependent" form') 62 in flags - "section" 277 - "page" 24 - "tab" 15; flags 13 - "step" 15 | "screen" for an app page, "section" for a part of it, "form" only for IRS forms. |
| Doing the sums | "figure / figured" 547 [37]; flags 183 - "compute / computed" 226 [11] on 109 screens; flags 39 - "determine" 63 - "work out" 32 - "calculate" 30 [10] - "refigure" 21 - "recompute" 10 [8] | "work out" in prose ("we work this out for you"); "Calculate my return" on the button. "Figure" is IRS dialect; "compute" is developer dialect. |
| Typing a value | "enter" 1,768 [175]; flags 597 - "report" 418 [69] - "type" 135 - "fill in / fill out" 105 - "provide" 83 - "input" 48 | "enter". Keep "report" for what goes to the IRS. |
| Choosing | "choose" 201 [29] - "select" 171 [126] - "pick" 77 [10] - "check" 67 (flags 49) - "mark" 34 (flags 33) - "tick" 27 | "choose" for options, "tick" or "check" (one of them) for checkboxes. |
| Last year | "earlier year(s)" 209 [53] - "last year" 122 [21] - "2025" 117 [9] - "prior year / prior-year" 47 [26]; flags 39 - "preceding" 3 | "last year (2025)" for the one year back; "earlier years" for more. Drop "prior-year". |
| The product | "we / our" 239 [10] - "the app" 50; flags 10 - "the application / this application" 29; flags 19 - "the program / the system" 6 - "TaxBeans" 3 | "we" or "TaxBeans". |
| Optional / required | trailing " *" 174 labels on 54 screens - "(optional)" 36 - "- optional" (e.g. `forms/form-business-property-sales.component.ts:114`) - "Optional." 14 - "if any" 69 [40] - "leave blank" 253 | mark the minority case only, the same way everywhere (see L-17). |
| Money back / to pay | "refund" 170 - "amount owed / you owe" 25 - "overpayment" 13 - "balance due" 3 - "tax due" 1 | "refund" and "amount you owe". |
| The return itself | "the return" 302; flags 74 - "your return" 77; flags 19 - "this return" 57; flags 80 - "tax return" 40 | "your return". |
| Giving an example | "for example" 292 - "such as" 128 - "e.g." 102 (60 in labels) - "etc." 13 in labels | "for example"; no "e.g." or "etc.". |
| Country | "U.S." 414 - "US" 21 (sidebar "Income earned in a US territory", option "US address") | "U.S." |
| Social Security | "Social Security" 208 - "social security" 136 | capitalised when it is the program or the card. |
| Dash | " - " 1,763 texts; " — " 288; "–" 10 (statement titles use "—" 32 times and " - " 4 times) | one dash style. |

### L-11 The user is called four things, and one of them collides with a filing status
- Screen(s): tabs, sidebar labels, titles and notes on 25 screens ("Family Head"); 31 screens ("taxpayer"); tax-return sidebar "Form 2555 (Family Head)", "Schedule SE (Family Head)" and 11 more.
- Kind: Language / Consistency | Severity: **High**
- What the user sees: tab "Family Head"; option "Same as the Family Head's address"; validation "{…}: select whether this 1099-R is the taxpayer's or the spouse's." (`forms/form-other-earned-income.component.ts:214`); flags "Medicaid waiver payments ({…} side)" where the value is "taxpayer" or "spouse" (`be:microservices/Line1WageComputations.java:234`); dialog text "Statement belongs to the spouse".
- Why it hurts: "Family Head" is not an IRS or everyday term, and "Head of household" (59 mentions on 21 screens) is a filing status with strict rules. A single parent reading "Family Head" next to "Head of household" will think they are the same thing.
- Suggested direction: show first names once known ("Maria", "Daniel"); before that "You" and "Your spouse". Never "taxpayer", "primary" or "side".
- Shared by: 121 UI mentions + 28 flag mentions.

### L-12 "Form" means an IRS form, a paper the user received, and a screen of the app
- Kind: Language / Consistency | Severity: Medium
- What the user sees: flags say 'Open the "Dependent" form for {…} and correct the date of birth.' (`be:` DEPENDENT_DATE_OF_BIRTH_INVALID) and also "Open the Business property sales screen and check ..." (FORM_4797_1099S_PROCEEDS_DIFFER) and "on the Income adjustments form" and "Complete the Adoption expenses screen". In flags: 'Open the "X" form' 44 times, "screen" 231 times. Sidebar section "Statements" holds Forms W-2 and 1099; the button says "Upload statement"; a question asks "Did you upload your SSA-1099?"; the toolbar label says "Entry" with "Add another" / "Delete".
- Why it hurts: "Open the form" could mean the IRS form in the Tax Return section, which is read-only.
- Suggested direction: as in the table. One sentence pattern for every pointer: "Go to <screen name> and <do what>" - and make the screen name a link.

### L-13 The main action has three verbs
- Kind: Consistency | Severity: Medium
- What the user sees: button "Compute return" (`components/app.topbar.ts:50`); 44 tax-return screens say 'Inputs have changed since the last computation. Click "Compute return" in the header to refresh.' and one says 'Inputs changed. Click "Compute return" to refresh.'; dialogs "Before we compute", "Compute anyway", "Your return was not computed", "We can't generate your return until {…} item(s) are fixed"; notes say the credit "is figured for you" (547 uses of figure) and elsewhere "calculate" (30) and "work out" (32).
- Why it hurts: "compute", "inputs", "header" and "refresh" are developer words; "generate" in the same flow suggests a different action.
- Suggested direction: "Calculate my return" everywhere; banner "You changed something. Calculate again to update this form."
- Shared by: 52 uses of "Compute return", 45 of "in the header".

### L-14 Buttons: one job, several names
- Kind: Consistency | Severity: Medium
- What the user sees (193 distinct button labels):
  - Empty a section: "Clear" (448 buttons on 109 screens). Take a row away: "Remove" (106 on 72 screens), "Remove vessel", "Remove group", "Remove this participant's distribution". Statements: "Delete" (toolbar) and "Delete selected" (person tabs). Whole screen: "Reset" with tooltip "Clear everything on this screen and start over". The confirmations then mix all three verbs: "Remove this employer? This will delete the data in this section and cannot be undone." / "Clear this entry? This will delete the data ..." / "Clear this section? This will remove any entered data ..." (x115).
  - Add: 91 variants, 136 buttons. With article "Add an employer" (2), without "Add employer" (4), "Add another employer" (2); "Add entry" (3), "Add another" (1), "Add firm" (2), "Add child" (1) next to "Add a dependent" (2), "Add a student" (3).
  - Navigation: "Prev" / "Next" (`components/form-actions.component.ts:33`, `:52`), "Back", "Back to {…}", "Back to app", "Continue", "Continue anyway", "Continue to Prior-year carryovers".
  - Save: "Save", "Save changes", "Verify & Save", "Verify and save", "Save triage"; result "Saved successfully" (51, statements) vs "Saved." / "Saved. Still to answer: {…}." (personal screens).
  - Output: "Save as PDF" on 46 return forms and "Print" once; the owner's brief calls the action Print.
  - Change an answer: "Change my answer" (2) and "Change answer" (2).
- Suggested direction: one verb per job - "Clear" (empty but keep), "Remove" (take away a row; also for statements), "Start over" (whole screen); "Add <a thing>" for the first and "Add another <thing>" after it; "Back" / "Next"; "Save"; "Saved."; "Print" and "Download PDF" as two clear actions.
- Shared by: 109 screens (Clear), 72 (Remove), all personal screens (Prev / Next).

### L-15 Yes / No answers come in 43 spellings
- Kind: Consistency | Severity: Low
- What the user sees: plain "Yes" / "No" (701 uses) and also "Yes (10%)" / "No (25%)", "Yes (10% applies)" / "No (25% applies)", "Yes, confirmed", "Yes, include it now", "No, a Roth IRA", "Yes - enter the exception below", "No - the full 10% additional tax applies", "Yes — at least one firm fits the description above.", "No — none of {…} work in 2026 fits.", "Yes (> 2%)", "Yes — shared". Three separators (comma, hyphen, long dash), with and without a final period.
- Suggested direction: "Yes" / "No" alone wherever the question can carry the detail; otherwise one pattern "Yes - <consequence>".

## E. Label style

Measured on the 1,263 distinct labels that are in personal-screen markup (2,055 occurrences). A further 2,495 label-like strings are built in TypeScript row lists and were not style-graded.

| Measure | Labels | Share |
|---|---|---|
| Ends with "?" | 319 | 25% |
| Starts like a question (Did / Is / How ...) | 269 | 21% |
| Question wording but no "?" | 31 | 2% |
| Imperative (Enter / Select / Describe ...) | 5 | 0% |
| Noun phrase | 895 | 71% |
| Ends with ":" | 7 | 1% |
| Ends with "." | 12 | 1% |
| Ends with " *" typed into the text | 119 | 9% |
| "(optional)" | 19 | 2% |
| "if any" / "(if ...)" | 21 | 2% |
| Title Case | 11 | 1% |
| Contains "$" | 13 | 1% |
| "USD" / "($)" | 3 | 0% |
| Contains "%" or "percent" | 36 | 3% |
| Contains a line / box / Part reference | 128 | 10% |
| Contains a form or schedule number | 126 | 10% |
| Contains parentheses | 389 | 31% |
| Contains "e.g." / "i.e." / "etc." | 7 | 1% |
| Contains a run-time name | 195 | 15% |
| 20 words or more | 68 | 5% |
| 30 words or more | 17 | 1% |

### L-16 Questions and noun phrases are mixed on the same screen
- Kind: Consistency | Severity: Medium
- What the user sees: a quarter of labels are questions, 71% are noun phrases. On one screen: "{…} receive tip income that was not fully reported to {…} employer in 2026?" then "Employer name *", "Total cash and charge tips received *", then again "{…} have adequate records showing {…} actual unreported tips are less than the allocated amount?" (`forms/form-tip-income-taxpayer.component.ts:108-237`). 31 labels are worded as questions with no question mark: "How you got it", "How the value was found" (`forms/form-form-8283.component.ts:174`, `:198`), "Who paid it" (`forms/form-interest-income-spouse.component.ts:318`), "Why" (`forms/form-education-credits.component.ts:401`), "What {…} actually earned in those months" (`forms/form-childcare-expenses.component.html:518`).
- Suggested direction: a rule - Yes/No and choices are questions ending in "?"; values to type are short noun phrases; nothing else.

### L-17 Required and optional are marked five ways, and on most screens not at all
- Kind: Consistency / A11y | Severity: Medium
- What the user sees: " *" typed at the end of the label text on 49 screens ("Employer name *", "Do you want $3 to go to the Presidential Election Campaign Fund? *"); "(optional)" on 20 screens ("Describe {…} records (optional)"); both on 15 screens; neither on 64 of 118 personal screens. Also "- optional" ("AMT depreciation, if different - optional"), "Optional." as a hint (14), "if any" (40 labels), "(leave blank if ...)" inside labels (24). No screen explains what the asterisk means (no legend text was found in any template).
- Why it hurts: the asterisk is part of the text, so a screen reader reads "star"; a user cannot tell whether an unmarked field on an unmarked screen is required.
- Suggested direction: decide once (mark only optional fields, with the word "optional" after the label, styled, not typed); put blank-means-zero rules in the hint line.

### L-18 Labels that are paragraphs
- Kind: Language | Severity: Medium
- What the user sees: 68 labels of 20+ words, 17 of 30+. Checkbox labels that carry the whole explanation: "Retired public safety officer — health insurance — Your spouse is a retired firefighter, law enforcement officer, or similar public safety officer, and pays qualifying health or long-term care insurance premiums from their pension. Up to $3,000 per year can be ..." (43 words, `forms/form-pension-annuity-income-spouse.component.ts:686`). Two questions in one: "Was {…} home the main home of the qualifying person for more than half of 2026, AND Did you pay more than half the cost of keeping up that home for 2026?" (`forms/form-childcare-expenses.component.html:59`). Five conditions in one: "{…} sell investments or other property, get capital gain distributions, have a capital loss carried over, or still hold a Qualified Opportunity Fund investment made in 2018-2025, in 2026? *" (`forms/form-capital-gain-loss-taxpayer.component.ts:477`). 31% of labels contain a parenthesis.
- Suggested direction: one idea per question; the label names the thing, a one-line hint gives the example, help gives the rule.

### L-19 Units, formats and placeholders
- Kind: Consistency | Severity: Low
- What the user sees: the unit is in the label in three ways - "(%)" ("Your share of the farm rental (%) - blank for 50/50", `forms/form-farm-rental.component.ts:93`), "USD" as loose text next to amounts ("{…} - box 3 USD", `forms/form-other-earned-income.component.html:342`; "USD" as a stand-alone text, `forms/form-combat-pay-taxpayer.component.ts:78`), and "$" inside the label (13). Most money labels carry no unit. No label gives a date format; placeholders give "YYYY" (5), "YYYY-MM-DD" (1) and "(MM/YY)" (1); help for the date of birth says "Type the 8 digits (year, month, day; the dashes are added for you)" (`forms/form-identification-taxpayer.component.ts:501`), which is year-first - not how Americans write dates. Placeholders: 454 (205 distinct); "Select" 91 times and "Enter value" 55 times say nothing; 57 only restate the label ("Password" / "Password", "State *" / "Select state", "Entry" / "Select entry"); real examples exist on a few screens only ("e.g. 123 Main St", "e.g. Emma Smith", "e.g. Software Engineer"). Abbreviations in labels: "e.g." 60, "etc." 13, "incl." 3, "int." 1, "no." / "No." 2, "ID" 4.
- Suggested direction: unit shown by the control (a "$" or "%" adornment), never typed in the label; one date format, month first, stated once in the hint; placeholders only for a real example.

### L-20 Capitalisation and titles
- Kind: Consistency | Severity: Low
- What the user sees: sentence case is the clear norm (only 11 Title Case labels: "Spouse's Social Security Number (SSN) or ITIN *", "Spouse's Identity Protection PIN (IP PIN)", "Employer Identification Number (Box b) *"). Sidebar "Child Tax Credit settings" vs "Earned income credit". Statement screen titles use three patterns: 36 "Form 1099-INT — Interest Income", 13 "Form 1095-A (Health Insurance Marketplace Statement)", 8 number only ("Form 1042-S", "Form 3921", "Form 5498", "Form W-2"), with "—" on 32 and " - " on 4 ("Form 1099-MISC - Miscellaneous Information", the three Schedule K-1 titles). Tax-return titles: "Form 2441" alone (`forms/form-tax-return-2441.component.html:3`) next to "Form 8990 — Limitation on Business Interest Expense Under Section 163(j)". 94 personal screen titles carry an owner suffix "({…})" - e.g. "Tip income ({…})" - while the sidebar item for the same screen is "Tips": title and sidebar name differ on many screens ("Employment" / "Employment income ({…})", "Tips" / "Tip income ({…})").
- Suggested direction: one title pattern "<plain name> (Form N)"; the screen title equals the sidebar name.

## F. Notes and help

| | Texts | Words | Median words | 90th percentile | Max | 10 or fewer | 11-25 | 26-50 | 51-100 | Over 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| On-screen notes / hints / warnings, personal | 1,709 | 38,087 | 17 | 44 | 160 | 352 | 855 | 394 | 104 | 4 |
| On-screen notes, statement wrappers | 117 | 2,169 | 14 | 38 | 82 | 31 | 58 | 24 | 4 | 0 |
| On-screen notes, tax-return wrappers | 84 | 1,194 | 15 | 19 | 24 | 14 | 70 | 0 | 0 | 0 |
| On-screen notes, shell / auth / shared | 338 | 4,700 | 13 | 24 | 81 | 148 | 164 | 23 | 3 | 0 |
| Help-modal paragraphs | 2,849 | 140,447 | 40 | 104 | 359 | 357 | 570 | 805 | 802 | 315 |

### L-21 The product carries a book of help: 140,000 words behind 1,349 help icons
- Screen(s): all personal screens; the largest are Standard or itemized deductions 4,912 help words, Business income 4,244, Rental & royalty 4,156, Interest income 4,059, IRA income 3,886, Other incomes 3,728, Income adjustments 3,649, Dependent 3,415.
- Kind: UX / Language | Severity: **High**
- What the user sees: an (i) icon on nearly every field (the icon-to-field ratio is 0.9 or more on 39 of the 86 screens with 5+ fields). Behind each, a modal with a median of 40 words a paragraph and several paragraphs; 315 paragraphs are over 100 words; the longest is 359 words ("What counts as a digital asset ...", `data/digital-assets-help.ts:9`).
- Why it hurts: when every field has help, the icon stops meaning "this one is tricky"; and the goal is to save the user's time - nobody reads 4,000 words for one screen. A lot of this help exists because the label is a term or a line number: 74 help paragraphs open by defining a term ("A qualified adoption assistance program is ...", `data/adoption-expenses-help.ts:181`), 117 help titles carry a line or form reference ("Line 13a - other credit recaptures", `data/other-tax-items-help.ts:220`), 164 help paragraphs begin "Line N" / "Form N".
- Suggested direction: fix the label first, then a one-line hint for the common case; keep the modal for the few genuinely hard fields; cap help at about 80 words with "more" for the rest; move legal detail and sources to the end.
- Shared by: 113 of 118 personal screens have help icons.

### L-22 Walls of text on screen - the 30 longest notes
- Kind: UX / Language | Severity: Medium
- Note: only 62 notes on personal screens are always visible (1,772 words); 1,647 are inside gated blocks or set from code (36,315 words). So the screens are calm at first and grow as answers are given - the long warnings below appear exactly when the user has just done something unexpected.

| Words | Shown | Type | Where | Starts |
|---|---|---|---|---|
| 160 | set from code | note | `data/own-business-credit-config.ts:138` | One row for each employee who worked for the business in 2026, including seasonal workers and former employees you paid premiums for. Don't list the o … |
| 122 | when a condition is met | warning-note | `forms/form-medicaid-waiver-spouse.component.ts:470` | Payments are nontaxable only when the person cared for lives in your spouse's home. You answered No, but qualified (nontaxable) amounts are entered ab … |
| 120 | set from code | note | `forms/form-prior-year-carryovers.component.ts:142` | If your {…} capital losses were more than the $3,000 limit ($1,500 if married filing separately), the unused part carries over to {…}. You have a carr … |
| 117 | when a condition is met | warning-note | `forms/form-medicaid-waiver-taxpayer.component.ts:482` | Payments are nontaxable only when the person cared for lives in {…} home. You answered No, but qualified (nontaxable) amounts are entered above. The r … |
| 98 | when a condition is met | note | `forms/form-interest-expense.component.ts:95` | Your spouse's / Your statements show USD of taxable interest (Forms 1099-INT boxes 1 and 3) and USD of ordinary dividends, USD of them qualified (Form … |
| 94 | when a condition is met | warning-note | `forms/form-employment-spouse.component.ts:135` | You have a Form 1099-NEC (Nonemployee Compensation) on file. Income on a 1099-NEC is contractor (self-employment) income — it is not wages from a Form … |
| 93 | when a condition is met | warning-note | `forms/form-ira-income-spouse.component.ts:224` | Heads-up: one of your spouse's Forms 1099-R has "taxable amount not determined" checked (box 2b), and you haven't declared any after-tax IRA basis bel … |
| 92 | when a condition is met | warning-note | `forms/form-employment-taxpayer.component.ts:133` | You have a Form 1099-NEC (Nonemployee Compensation) on file. Income on a 1099-NEC is contractor (self-employment) income — it is not wages from a Form … |
| 92 | when a condition is met | warning-note | `forms/form-ira-income-taxpayer.component.ts:220` | Heads-up: one of your Forms 1099-R has "taxable amount not determined" checked (box 2b), and you haven't declared any after-tax IRA basis below. Witho … |
| 90 | set from code | note | `forms/form-prior-year-carryovers.component.ts:160` | If your qualified business income was a net loss in {…}, the loss is carried forward and reduces your {…} qualified business income, even if the busin … |
| 90 | set from code | note | `data/own-business-credit-config.ts:87` | A credit of 20% of the wages paid to employees who live in an empowerment zone and do most of their work for the business there - counting up to $15,0 … |
| 89 | set from code | note | `forms/form-prior-year-carryovers.component.ts:152` | The same rule for a partnership, S corporation or trust activity reported to you on a Schedule K-1: losses not allowed on your {…} Form 8582 carry to … |
| 88 | when a condition is met | note | `forms/form-employment-spouse.component.ts:143` | You have a Form 1099-NEC (Nonemployee Compensation) on file but no Form W-2 (Wage and Tax Statement) for your spouse. If your spouse's employer paid t … |
| 88 | set from code | note | `forms/form-prior-year-carryovers.component.ts:193` | The first-time homebuyer credit for a home bought in 2008 is repaid over 15 years, in equal amounts starting with the 2010 return (usually $500 a year … |
| 86 | set from code | note | `data/own-business-credit-config.ts:185` | Instructions for Form 6765: "A partner or S corporation shareholder can't be treated as an eligible small business unless both the partnership or S co … |
| 85 | when a condition is met | warning-note | `forms/form-ira-income-spouse.component.ts:336` | Your spouse may not be eligible for this charitable-transfer exclusion. Direct IRA-to-charity transfers are allowed only when the IRA owner is at leas … |
| 84 | when a condition is met | note | `forms/form-employment-taxpayer.component.ts:141` | You have a Form 1099-NEC (Nonemployee Compensation) on file but no Form W-2 (Wage and Tax Statement). If your employer paid you as a contractor but yo … |
| 83 | set from code | note | `forms/form-prior-year-carryovers.component.ts:157` | You can deduct a business loss only up to the amount you have at risk in the business (cash and property you put in, and debts you are personally liab … |
| 82 | always | note | `forms/form-1095-c.component.ts:26` | Enter the information exactly as it appears on your Form 1095-C. Use values as printed; the app will normalize formats (e.g., dates, phone, ZIP/postal … |
| 82 | when a condition is met | warning-note | `forms/form-ira-income-taxpayer.component.ts:371` | You may not be eligible for this charitable-transfer exclusion. Direct IRA-to-charity transfers are allowed only when the IRA owner is at least age 70 … |
| 81 | always | note | `components/persistent-mfs-toggle-panel.component.ts:37` | MFS produces two separate returns — one for each spouse — instead of one joint return. It's the right choice when one spouse has large itemized deduct … |
| 81 | set from code | note | `forms/form-prior-year-carryovers.component.ts:146` | A net operating loss arises when your business, farm or casualty deductions are more than your income for the year. An NOL from {…} or earlier that yo … |
| 80 | set from code | note | `forms/form-pension-annuity-income-spouse.component.ts:2002` | A Form 1099-R with code 4 is from an inherited IRA or plan. If the original owner died on or after the date their own required withdrawals had to star … |
| 80 | always | note | `forms/form-prior-year-carryovers.component.ts:80` | Each spouse's carryovers are entered on that spouse's tab. On a joint return the two are added together. If you and your spouse filed a joint return f … |
| 78 | when a condition is met | note | `forms/form-medicaid-waiver-spouse.component.ts:185` | Payments from your spouse's own home-care business go on Schedule C (Profit or Loss From Business), not here. Add the business on Business income (Sch … |
| 78 | when a condition is met | note | `forms/form-tip-income-taxpayer.component.ts:274` | Enter the substantiated unreported tip amount. The answer says {…} {…} adequate records showing {…} actual unreported tips are less than the allocated … |
| 77 | set from code | note | `forms/form-pension-annuity-income-taxpayer.component.ts:1939` | A Form 1099-R with code 4 is from an inherited IRA or plan. If the original owner died on or after the date their own required withdrawals had to star … |
| 77 | set from code | note | `forms/form-prior-year-carryovers.component.ts:149` | Passive activity losses you could not deduct in {…} (because passive income was too small, or the $25,000 rental allowance was phased out) are prior-y … |
| 77 | set from code | note | `forms/form-prior-year-carryovers.component.ts:175` | Home-office deductions cannot be more than the income from the business. The expenses you could not deduct in {…} carry to {…}: operating expenses fro … |
| 77 | when a condition is met | note | `forms/form-tip-income-spouse.component.ts:276` | Enter the substantiated unreported tip amount. You said your spouse has adequate records showing actual unreported tips are less than the allocated am … |

- Suggested direction: a warning is one sentence of what is wrong plus one of what to do; the reasoning goes behind "Why?". The four 85-120 word IRA and Medicaid waiver warnings are the first to cut.

### L-23 Statement screens: the same instruction in at least 10 wordings, the same banner in 3
- Screen(s): 52 statement screens.
- Kind: Consistency | Severity: Low
- What the user sees: "Enter the information exactly as it appears on your Form 1099-INT." (27 screens), "... on Form 2439 ..." without "your" (3), plus eight longer variants: "Use amounts as printed; the app will normalize formats (e.g., \"$1,234.56\", \"USD 1234.56\", \"(1,234.56)\")" (Form W-2), "Use values as printed; the app will normalize formats (e.g., dates, phone, ZIP/postal, ..." (82 words, `forms/form-1095-c.component.ts:26`), "If a field is blank on your form, you may leave it blank here." After an upload: "Data was auto-extracted. Review before saving." (27), "Data was auto-extracted from your uploaded document. Please review all fields for accuracy before saving." (24), "Data was auto-extracted. Review each field before saving." (1). Saving: "Saved successfully" / "Save failed" (51 each).
- Why it hurts: "normalize formats" and "auto-extracted" are developer words; the differences have no meaning for the user.
- Suggested direction: one shared line: "Copy the boxes from your form. Leave a box empty if yours is empty." and "We read this from your upload. Please check every box before you save."

### L-24 Notes that repeat the label; placeholders that repeat the label
- Kind: Language | Severity: Low
- What the user sees: rare for notes (7 found, e.g. label "Number of months this year your pension payments were for" / note "Enter the number of MONTHS this year the payments were for — 12 for a full year ...", `forms/form-pension-annuity-income-taxpayer.component.ts:1009`). Common for placeholders: 57 of 454 (list in L-19), plus the validation line under a field that repeats the label a third time: label "Employer name *", placeholder "Employer legal name", error "Enter employer name." (`forms/form-tip-income-taxpayer.component.ts:160-167`).
- Suggested direction: label + (example placeholder only if useful) + error that says what is wrong ("Enter the name as it is on the W-2").

### L-25 Tax-return previews: the empty state talks about data and population
- Screen(s): about 44 tax-return previews.
- Kind: Language | Severity: Low
- What the user sees: "No Form 8889 data yet" / 'Enter HSA data and click "Compute return" in the header to populate the Form 8889 preview.' (`forms/form-tax-return-8889.component.html:9-10`); "No Form 5695 data yet. Enter the carryforward on Home energy credits under Deductions and compute the tax return to populate this form." (`forms/form-tax-return-5695.component.ts:69`); "Form 8801 is generated when a prior-year minimum tax credit carryforward is available against the current-year regular tax." (`forms/form-tax-return-8801.component.html:10`); "Loading Form 8889 template…" (about 44 screens); "Failed to fetch template (HTTP {…})"; toolbar "Show all fields" / "Hide all fields" with tooltip "Show field names inside every input" (46 screens - the owner has already ruled this out of production). Wrapper texts on these screens have the highest reading grade in the product (median 11.2).
- Suggested direction: "This form is empty because you have not entered an HSA. Go to HSA." / "Loading the form…" / "We could not load this form. Reload the page."

### L-41 Forms 8853 and 8889 under Statements: field labels and help are raw PDF field names (from code, not seen live)
- Screen(s): `forms/form-capital-statement.component.ts` with `forms/capital-statement-configs.ts` (configs "8853" from line 4911, "8889"); the shell offers 2439, 8853 and 8889 in the statement picker (`shell/shell.component.ts`, capitalStatementFormIds).
- Kind: Language / Trust | Severity: **High** if these fields are rendered - needs a live check
- What the user would see: label "Page1 0 F1 01 0", placeholder "Enter value", help 'Enter the value printed for "Page1 0 F1 01 0" on Form 8853.' (`forms/capital-statement-configs.ts:4920-4923`); 65 such generated help lines for the two forms (38 + 27). The screen title is "Form 8853" with the note "If a field is blank on your statement/form copy, you may leave it blank here."
- Why it hurts: the label is a machine name; nobody can fill the form from it. Also, Forms 8853 and 8889 are forms the filer fills in, not papers they receive, so "Statements" is the wrong home for them (the Incomes section already has "HSA (Form 8889)" and "Archer MSA / LTC (Form 8853)").
- Suggested direction: remove these two from the statement picker, or give every field its printed line text. The same file holds 1,098 more generated lines for ten forms that are not offered today.
- Shared by: 2 statement forms (65 fields); 10 more configs dormant.

## G. Warnings, errors and flags

Flag messages are shown in Get started > Your checklist ("Must fix" / "Note", with a "Fix" / "Review" button, `forms/form-your-checklist.component.ts:175-185`) and in the "Fix these items first" dialog after Compute return (`components/app.topbar.ts:263`).

| Measure (1,140 messages rebuilt from source) | All | Blocking (334) | Advisory (796) |
|---|---|---|---|
| Median length, words | 49 | 49 | 48 |
| 90th percentile / longest, words | 79 / 233 | 85 / 233 | 76 / 201 |
| Longer than 60 words | 27% | 29% | 27% |
| Median reading grade | 9.6 | 9.9 | 9.5 |
| Grade 12 or higher | 23% | 23% | 23% |
| Names a form or schedule number | 84% | 73% | 89% |
| Names a line or box number | 58% | 42% | 65% |
| Cites "Instructions for ..." / "Pub." | 50% | 37% | 55% |
| Cites a law section, regulation or notice | 19% | 18% | 20% |
| Gives a reason (because / so / only if / is more than ...) | 61% | 62% | 60% |
| Tells the next step (an instruction verb) | 70% | 89% | 63% |

Machine grade, one point each for: states the situation, gives a reason, tells the next step. All 1,140: 3 points 475 (42%), 2 points 543 (48%), 1 point 118 (10%), 0 points 4. Random sample of 160 (seed 20261210, marked in `data/lang_flags_graded.csv`): 3 points 61, 2 points 72, 1 point 27; median 47 words; next step 68%; reason 53%; form number 82%; line or box 60%; instructions cited 51%. I read the first 70 of the sample by hand to check the machine grade. It agrees on "next step" in about 9 of 10; it is generous on "reason" (a "so" or "only" is enough) and on "next step" for advisory flags whose only instruction is "attach a statement" or "check it". What the machine cannot see and the hand reading shows: in most advisory messages the situation is stated as form arithmetic ("line 14 = line 10", "Form 8829 line 35: ... is not on Schedule C line 30; it goes on Form 4684 line 27"), which a non-expert cannot turn into "what happened to my money".

### L-26 Flag messages are written in form-and-line language
- Screen(s): Your checklist; the Compute return dialogs.
- Kind: Language | Severity: **High**
- What the user sees: "Form 8615 line 2 is $2,700: the child takes the standard deduction, so the deductions entered as tied to the unearned income ({…}) don't change it (Form 8615 instructions, line 2)." (`be:` FORM_8615_LINE2_STANDARD_DEDUCTION); "{…} line 6 is {…}: {…} (Instructions for Form 8611, line 6)." (FORM_8611_LINE6_FIGURED); "Schedule 2 line 13h: 20% of the ${…} section 409A income on Form 1099-MISC box 15 / Form W-2 box 12 code Z (${…}) is entered. The tax also includes an interest amount figured under section 409A(a)(1)(B)(ii) ..." (`be:microservices/Misc1099Income.java:206`). 202 messages start with a form number; 133 start with a run-time value.
- Why it hurts: 84% of messages need the user to know a form number and 58% a line number to understand what is being said. The message reads as a note from the calculation to a tax preparer.
- Suggested direction: every flag = (1) what happened in money terms, (2) why in one clause, (3) the one action, with the screen name as a link. Form and line numbers go into an expandable "details" line. Cap at 40 words.
- Shared by: 959 of 1,140 messages name a form; 660 name a line or box.

### L-27 36 blocking flags do not say what to do; 296 advisory flags give no action, and only 6 of those say that nothing needs doing
- Kind: Language / UX | Severity: **High**
- What the user sees: blocking, no instruction: "Business casualties and thefts, {…}: property that was destroyed or stolen is no longer depreciated. If it is on the Depreciable assets form, record it as disposed of there." (FORM_4684_STOP_DEPRECIATING - the action is conditional and buried); "Business casualties and thefts, {…}: a home also used personally has its deductible loss figured under section 280A(c)(5) (Instructions for Form 4684, ...; Pub. 527 for a rental, Pub. 587 for a business). The full loss of ${…} is on line 27 until that amount is entered." (`be:microservices/HomeUsedPersonally.java:38` - blocking, and never says which amount to enter where). Advisory, informative only: "Community property: half of the community wages ... is reported on each ..." (COMMUNITY_PROPERTY_ALLOCATION_APPLIED); "Form 4797 line 37: your basis in \"the asset\" increases by ${…}, the recapture (Instructions for Form 4797)." Advisory with a vague action: "... Check it." (FORM_1099A_AMOUNT_REALIZED_MISMATCH).
- Why it hurts: the checklist labels advisory items "Note" with a "Review" button. A user cannot tell an FYI from something that changes their tax unless the message says so.
- Suggested direction: three visible kinds - "Must fix" (always with the action), "Please check" (a question the user can answer), "For your information" (ends with "Nothing to do").
- Shared by: 36 blocking and 296 advisory messages (machine check: no instruction verb). 9 advisory messages in all say "nothing to do" or "no action".

### L-28 The 40 worst flag messages, with rewrites
Chosen from the highest "burden" scores (length, grade, form / line / law references) and from the hand-read sample. Rewrites are language proposals; the tax content must be checked.

| # | Code | Kind | Words | Grade | Where | Message today (start) | Plain rewrite |
|---|---|---|---|---|---|---|---|
| 1 | MEDICAID_WAIVER_LINE1D_TAXABLE_OVERLAPS_W2_BOX1_* | blocking | 207 | 10 | `be:microservices/Line1WageComputations.java:234` | Medicaid waiver payments ({…} side): the row for payer '(unnamed)' has ${…} entered as 'Taxable payments not in W-2 box 1', but the matching W-2 has ${…} in Box 1 — the same dollars would appear on BOTH Line 1a (via the W-2) AND Line 1d (vi … | The same Medicaid waiver payment is counted twice: once on your W-2 and once on this screen. Open Medicaid waiver payments and either move the amount to 'Qualified payments' or delete the row. |
| 2 | ADOPTION_BENEFITS_SECTION_1372_DISALLOWED | advisory | 116 | 17 | `be:microservices/Line1WageComputations.java:1605` | ${…} of W-2 box 12 code T employer-provided adoption benefits was treated as taxable wages on Form 1040 line 1f because you marked the issuing employer as a Subchapter S corporation in which you owned more than 2% of the stock or voting pow … | $X of adoption help from your employer is taxed as wages. You own more than 2% of that company, and owners cannot get this benefit tax-free. Nothing to fix. |
| 3 | ADOPTION_BENEFITS_SECTION_1372_ATTRIBUTION_REMINDER | advisory | 136 | 13 | `be:microservices/Line1WageComputations.java:1630` | You are claiming the IRC §137 employer-provided adoption-benefits exclusion on a joint return and answered No to the §1372 Subchapter S corporation owner screening. Reminder: §1372 ownership is measured under IRC §318, which ATTRIBUTES stoc … | Check one answer: does your spouse, parent, child or grandchild own shares in the company that paid your adoption benefits? Their shares count as yours. If together you own more than 2%, change the owner answer on Adoption expenses to Yes. |
| 4 | FORM_4797_MIXED_COMPUTED_TRANSCRIBED | advisory | 101 | 17 | `be:microservices/TaxReturnComputeService.java:3827` | This return has both a Form 4797 disposition entered with raw Part III inputs (which the app computes) and a separately-transcribed §1231 amount (Part I line 7). The app supersedes any transcribed line 7 on the computed entry, and it combin … | You entered business property sales two ways: some with full details and some as a total only. The two are not netted against each other. Enter every sale with full details on Business property sales. |
| 5 | BOND_PREMIUM_EXCEEDS_INTEREST | advisory | 142 | 10 | `be:microservices/TaxReturnComputeService.java:5940` | Your amortizable bond premium on taxable bonds is more than the interest those bonds paid this year, so the taxable interest on Form 1040 line 2b was reduced to $0 and the remaining ${…} was carried to Schedule A line 17f as an itemized ded … | The bond premium you entered is more than the interest those bonds paid, so no bond interest is taxed and the extra $X goes to itemized deductions. Please check box 11 of your Form 1099-INT - this is unusual. |
| 6 | MEDICAID_WAIVER_SCHEDULE_C_* | blocking | 148 | 12 | `be:microservices/Line1WageComputations.java:129` | Medicaid waiver payments ({…} side) cannot be filed on this return as marked. You answered Yes to 'Do you run a home-care business as a sole proprietor that receives these payments?' — when you run a home-care business as a sole proprietor, … | You said you run a home-care business, so these payments belong to that business - but no business is entered. Add it under Business income, or change the home-care business answer to No. |
| 7 | OTHER_INCOME_SECTION_962_ELECTION_OUT_OF_SCOPE | blocking | 110 | 11 | `be:microservices/Schedule1Computations.java:253` | You elected Internal Revenue Code §962 (corporate-rate treatment of a Controlled Foreign Corporation inclusion) AND left the inclusion on Schedule 1 line 8n / 8o. That taxes the same income twice — once at graduated individual rates through … | This foreign-company income is being taxed twice. Because you chose the corporate-rate option, remove the amount from Other incomes. |
| 8 | CHAPTER11_BUSINESS_INCOME_NOT_SUPPORTED_* | blocking | 91 | 11 | `be:microservices/ClergySeLine2.java:52` | You are a debtor in a chapter 11 bankruptcy case and have business or farm income (Schedule C or F). While the case is open that net profit or loss goes on the bankruptcy estate's return (Form 1041), not on Form 1040, but the self-employmen … | TaxBeans cannot prepare this return: business or farm income during an open chapter 11 bankruptcy must be split with the bankruptcy estate. Please use a tax professional. |
| 9 | OID_BOX2_OVERRIDE_EXCEEDS_TOTAL_* | blocking | 89 | 7 | `be:microservices/TaxReturnComputeService.java:17902` | 1099-OID box 2 ({…} side): you entered {…} as the taxable portion override, but the box 2 amounts on your uploaded 1099-OID statements add up to only {…}. Filing as-is would inflate Form 1040 Line 2b (taxable interest) above what your 1099- … | The taxable amount you typed for box 2 ($X) is more than box 2 on your Forms 1099-OID ($Y). Lower the amount on Interest income, or add the missing Form 1099-OID. |
| 10 | FORM_8824_AND_FORM_4797_LINE5_BOTH_POPULATED_DOUBLE_COUNT_RISK | advisory | 72 | 15 | `be:microservices/CapitalGainLossComputations.java:216` | Form 8824 like-kind exchange recognized gain auto-flows to Schedule D line 11, AND Form 4797 line 5 is also populated with a like-kind-exchange amount. Per the IRS Form 8824 instructions, report the recognized gain on EITHER Schedule D OR F … | The gain from your property swap is entered twice. Clear it in one place: Business property sales or Like-kind exchanges. |
| 11 | FORM8919_CODE_H_1099_* | blocking | 226 | 10 | `be:microservices/Line1WageComputations.java:913` | Form 8919 row for {…} on the {…}'s form is marked reason code H but you said you did NOT receive a Form 1099-MISC or 1099-NEC from this firm. Per the Instructions for Form 8919, reason code H applies ONLY when you received BOTH a Form W-2 a … | Reason H needs both a W-2 and a 1099 from the same firm, but you said you got no 1099. Open Uncollected Social Security and pick another reason, or change the 1099 answer. |
| 12 | FORM_4797_RECAPTURE_MULTI_BUSINESS | blocking | 111 | 14 | `be:microservices/TaxReturnComputeService.java:3812` | Your Form 4797 depreciation recapture could not be automatically attributed to a specific business or farm because you have more than one Schedule C or farm (or a qualified joint venture). It was reported as ordinary income on Schedule 1 li … | We could not tell which of your businesses sold this equipment. Open Business property sales and choose the business, so its profit is counted for the business deduction. |
| 13 | FORM_4852_AMBIGUOUS_SUBSTITUTE_TYPE_* | blocking | 106 | 12 | `be:microservices/TaxReturnComputeService.java:13528` | Form 4852 entry {…} on the {…}'s form has BOTH W-2-substitute (line 7) AND 1099-R-substitute (line 8) inputs without an explicit Substitute Form Type. Without the explicit type, the federal income tax withheld would be silently classified a … | Tell us what this substitute replaces. Open Missing or wrong W-2 or 1099-R and pick 'Form W-2' or 'Form 1099-R'. |
| 14 | PENSION_ANNUITY_METHOD_BOTH_SELECTED_* | blocking | 115 | 17 | `be:microservices/TaxReturnComputeService.java:21704` | Both the Simplified Method (IRS Publication 575) and the General Rule (IRS Publication 939) are selected for {…}. Per Internal Revenue Code §72(d) the two basis-recovery methods are mutually exclusive — each annuity stream uses exactly one … | Two calculation methods are chosen for this pension. Only one is allowed. Open Pension withdrawals and keep one. |
| 15 | PENSION_BASIS_RECOVERY_PER_ANNUITY_LIMITATION_* | blocking | 157 | 20 | `be:microservices/TaxReturnComputeService.java:21939` | {…}{…} has {…} pension/annuity statements (Form 1099-R non-IRA + Form RRB-1099-R) attributed and the {…} elected. IRS Publication 575 + Publication 939 require basis-recovery to be computed SEPARATELY per annuity stream (each annuity has it … | You have more than one pension with after-tax money in it. TaxBeans works these out together, which may be slightly off. To be exact, enter the taxable amount of each pension yourself. |
| 16 | FORM_8606_LINE4_EXCEEDS_LINE1_TAXPAYER | blocking | 68 | 11 | `be:microservices/TaxReturnComputeService.java:19099` | Taxpayer Form 8606 line 4 (contributions made after year-end for the tax year) of ${…} is larger than line 1 (current-year nondeductible contributions) of ${…}. Per IRS Form 8606 instructions, line 4 must be a subset of line 1. IRS document … | Your spouse's IRA contributions made after year-end ($X) are more than their total contributions for the year ($Y). Open IRA income and correct one of them. |
| 17 | PENSION_WRITE_IN_CODE_REQUIRES_TEXT_* | blocking | 127 | 10 | `be:microservices/TaxReturnComputeService.java:22066` | You answered Yes to 'Has your tax professional or a specific IRS instruction told you to add a special note next to your pension income?' for {…} but left both 'Note text' and 'Amount associated with this note (if any)' blank. Per IRS Form … | You said a special note is needed for your pension but did not type it. Open Pension withdrawals and enter the note, or change the answer to No. |
| 18 | SCHEDULE_A_CLAIM_OF_RIGHT_DEDUCTION_ADVISORY | advisory | 44 | 13 | `be:microservices/ScheduleAComputations.java:1086` | Claim-of-right repayment (${…}) is deducted on Schedule A line 17h under the IRC §1341 deduction method. You may instead take the §1341 credit (Schedule 3 line 13b) if it produces a lower total tax — the law lets you use whichever remedy is … | You paid back $X of income from an earlier year. It is taken as a deduction. A credit might save more - you can choose it on Other payments / credits. |
| 19 | QCD_EXCEEDS_ANNUAL_CAP_* | advisory | 121 | 10 | `be:microservices/QcdCapMessages.java:29` | {…} Qualified Charitable Distribution of ${…} exceeds the {…} annual per-person cap of {…} (Internal Revenue Code §408(d)(8)(A)). {…} was excluded from Line 4b; the remaining ${…} is taxable. Because that ${…} IS included in your income, it … | Your IRA gifts to charity ($X) are over this year's limit ($Y). The extra $Z is taxed, but it was added to your charitable gifts if you itemize. |
| 20 | FORM_8283_DETAIL_REQUIRED | blocking | 55 | 13 | `be:microservices/ScheduleAComputations.java:585` | You claimed ${…} of noncash charitable contributions (including $, but no Form 8283 detail has been entered. Form 8283 is required for total noncash gifts above $500 (IRC §170(f)(11)(B)), and the per-item values decide whether a qualified a … | You gave more than $500 of goods to charity. List each gift on Noncash charity so the deduction is allowed. |
| 21 | COMMUNITY_PROPERTY_ALLOCATION_APPLIED | advisory | 48 | 11 | `be:microservices/CommunityProperty.java:126` | Community property: half of the community wages (including tips and household wages entered on the forms) / interest / dividends / capital gains of both spouses (and of the tax withheld on them) is reported on each separate return (Pub. 555 … | You live in a community property state and file separately, so half of each spouse's pay, interest and other shared income is on each return. Nothing to fix. |
| 22 | FORM_8611_LINE6_FIGURED | advisory | 12 | 3 | `be:microservices/Form8611Compute.java:167` | {…} line 6 is {…}: {…} (Instructions for Form 8611, line 6). | We worked out the housing credit pay-back amount for you: $X. |
| 23 | FORM_8611_LINE4_DIFFERS_FROM_TABLE | advisory | 22 | 2 | `be:microservices/Form8611Recapture.java:77` | {…} line 4: you entered {…}; {…}, for which the table in the Form 8611 instructions gives {…}. Your entry is used. | The percentage you typed (X) is different from the IRS table (Y). Yours is used. Please check it. |
| 24 | FORM_8615_LINE2_STANDARD_DEDUCTION | advisory | 31 | 9 | `be:microservices/Form8615Line5Worksheets.java:79` | Form 8615 line 2 is $2,700: the child takes the standard deduction, so the deductions entered as tied to the unearned income ({…}) don't change it (Form 8615 instructions, line 2). | The deductions you entered for the child's investment income do not change the result; the standard $2,700 is used. |
| 25 | FORM_4684_BUSINESS_CASUALTY_INCOMPLETE | blocking | 18 | 7 | `be:microservices/Form4684SectionB.java:745` | Business casualties and thefts, {…}: {…} Open the "Business casualties and thefts (Form 4684)" form to fix it. | Business casualties and thefts: [what is missing, in words]. Open that screen to finish it. |
| 26 | FORM_1099A_AMOUNT_REALIZED_MISMATCH | advisory | 31 | 7 | `be:microservices/ForeclosureSaleCheck.java:82` | The Form 8949 or Form 4797 sale for the Form 1099-A property shows proceeds of ${…}, but the amount realized is ${…} (FMV, recourse debt; Pub. 4681 Table 1-1). Check it. | The sale price you entered for the repossessed property ($X) does not match the amount worked out from Form 1099-A ($Y). Please check the sale on Capital gain/loss. |
| 27 | FORM_3800_PART_IV_ONE_TOTAL | advisory | 53 | 9 | `be:microservices/Form3800Fields.java:293` | General business credit (Form 3800): Part IV lists each credit carried over on its own line, with the tax year it came from (column (b)). A carried credit here has no year or credit - list each credit, its year and amount on the General bus … | A business credit carried from an earlier year is missing its year or type. Open General business credit and enter each credit with its year. |
| 28 | FORM_8826_NOT_ELIGIBLE | advisory | 31 | 9 | `be:microservices/Form8826Compute.java:70` | {…}: only an eligible small business - gross receipts of $1,000,000 or less for the preceding year, or no more than 30 full-time employees (IRC 44(b)) - gets the credit. None is figured. | No disabled access credit: it is only for businesses with sales of $1,000,000 or less last year, or 30 or fewer full-time employees. |
| 29 | FORM_6252_RECAPTURE_DIFFERS | advisory | 35 | 9 | `be:microservices/Form6252Compute.java:273` | Installment sales, {…}: the ordinary income recapture entered ({…}) differs from the {…} figured from the sale (Form 4797 Part III). The amount entered is used on Form 6252 line 12 and as the additional | The depreciation pay-back you typed (X) is different from what the sale details give (Y). Yours is used. Please check it on Installment sales. |
| 30 | AOTC_STUDENT_NOT_MATCHED_TO_FORM_8862_RECERT | advisory | 46 | 13 | `be:microservices/EducationCreditComputations.java:763` | {…}'s American opportunity credit was not allowed because the student could not be matched to a Form 8862 Part IV recertification entry by SSN. If you recertified this student on Form 8862, enter their SSN there so it matches the SSN on you … | No college credit for [name]: we could not match this student to your earlier-denial form. Enter the student's Social Security number on Credits after disallowance. |
| 31 | DEPENDENT_NOT_CLAIMABLE | advisory | 45 | 11 | `be:microservices/DependentQualification.java:314` | A person on Dependents can't be claimed as a dependent ({…}), so they are left off the Form 1040 Dependents section and don't make you head of household (Form 1040 instructions, Who Qualifies as Your Dependent). If an answer is wrong, corre … | [Name] cannot be claimed as your dependent ([reason]), so they are left off the return. If that is wrong, correct the answers on Dependent. |
| 32 | K1_INVESTMENT_INTEREST_ON_FORM_4952 | dynamic | 65 | 16 | `be:microservices/K1CodedItems.java:345` | Schedule K-1 investment interest expense (code H, ${…}) is on Form 4952 line 1. It is deductible only up to your net investment income, and neither the investment interest form nor a K-1 (1065 box 20 code A / 1120-S box 17 code A / 1041 box … | The $X of investment loan interest from your Schedule K-1 cannot be deducted this year because no investment income is entered. It is saved for next year. |
| 33 | FORM_8960_K1_1041_NEGATIVE_H_MAGI | advisory | 52 | 10 | `be:microservices/K1OtherInformation.java:135` | A Schedule K-1 (Form 1041) box 14 code H amount is negative. It is on Form 8960 line 7; if the trust's statement says part of it also adjusts MAGI, that MAGI change (Form 8960 line 13) is not made by this return (Instructions for Form 8960, … | A trust reported a negative investment-income amount. If the trust's statement says it also changes your income for the investment tax, TaxBeans does not make that change - check with the trustee. |
| 34 | LINE_17H_FLAG | advisory | 57 | 7 | `be:microservices/Misc1099Income.java:206` | Schedule 2 line 13h: 20% of the ${…} section 409A income on Form 1099-MISC box 15 / Form W-2 box 12 code Z (${…}) is entered. The tax also includes an interest amount figured under section 409A(a)(1)(B)(ii) (Instructions for Schedule 2, lin … | A 20% extra tax on deferred pay ($X) was added. Interest may also be due - if your statement shows it, enter the full amount on Other tax items. |
| 35 | DEPENDENT_CARE_OWN_BUSINESS_DEDUCTED | advisory | 51 | 14 | `be:microservices/Wave2FieldsW0.java:198` | Form 2441 line 24: ${…} of deductible dependent care benefits was included on the employee benefit programs line (Schedule C line 14 or Schedule F line 15) of the business you named, or on its own Schedule E line 28 "UPE" line for the partn … | $X of your own dependent-care benefits was deducted in your business. Nothing to fix. |
| 36 | FORM_8978_NEGATIVE_ADJUSTMENT_UNUSED | advisory | 59 | 14 | `be:microservices/Form8978NegativeAdjustment.java:130` | Form 8978 line 14 decreases tax by more than this return can use: the Negative Form 8978 Adjustment Worksheets (Form 1040 instructions, Schedule 3 line 6l and Schedule 2 line 13z) apply it against Form 1040 line 18 and the chapter 1 taxes i … | A partnership adjustment lowers your tax by more than this return can use. $X of it is lost. |
| 37 | ADOPTION_BENEFITS_OFF_W2_NOT_SPECIAL_NEEDS_CHILD_* | blocking | 86 | 14 | `be:microservices/Line1WageComputations.java:1907` | Child {…} has employer adoption benefits entered without a corresponding W-2 box 12 code T amount. Per IRS Form 8839 Part III instructions and IRC §137(a)(3), off-W-2 employer benefits are allowed ONLY when the child is a child with special … | Adoption benefits for child [n] are entered, but no W-2 shows them. That is allowed only for a special-needs adoption that became final this year. Mark the child as special needs, or remove the benefit. |
| 38 | FORM_4797_POSSIBLE_SECTION_1250_REAL_PROPERTY | advisory | 145 | 15 | `be:microservices/TaxReturnComputeService.java:3882` | One of your Form 4797 business-property sales looks like real estate (a building or other real property), but because no §1250 "additional depreciation" was entered, the app recaptured all of its depreciation as ordinary income (taxed at yo … | One sale looks like a building, but it is being taxed like equipment (a higher rate). If it was a building, open Business property sales and choose 'Building or other real property'. |
| 39 | SCHEDULE1_LINE11_NOT_ELIGIBLE_EDUCATOR_* | advisory | 111 | 14 | `be:microservices/Wave2FieldsW2.java:154` | Educator expenses (Schedule 1 line 11): the Income adjustments form says {…} did not work at least 900 hours in a school year as an early childhood or kindergarten through grade 12 teacher, instructor, counselor, principal or aide, so the e … | No teacher-expense deduction: you said [name] did not work 900 hours in a school this year. If they did, change that answer on Income adjustments. |
| 40 | OID_BOX2_TAX_EXEMPT_EXCEEDS_TOTAL_* | blocking | 114 | 8 | `be:microservices/TaxReturnComputeService.java:17883` | 1099-OID box 2 ({…} side): you entered {…} as the tax-exempt portion, but the box 2 amounts on your uploaded 1099-OID statements add up to only {…}. Filing as-is would overstate Form 1040 Line 2a (tax-exempt interest) and understate Line 2b … | The tax-free amount you typed for box 2 ($X) is more than box 2 on your Forms 1099-OID ($Y). Lower it on Interest income, or add the missing form. |

### L-29 Internal wording leaks into messages
- Kind: Language / Trust | Severity: Medium
- What the user sees:
  - Developer view of the data: "({…} side)" for taxpayer / spouse; "the row for payer '(unnamed)'" (10 messages use "(unnamed)"); "Form 4852 entry {…} on the {…}'s form"; "the Form 8824 statement entry"; "raw Part III inputs (which the app computes) and a separately-transcribed §1231 amount"; "auto-flows to Schedule D line 11"; "is also populated"; "would be silently classified ... and routed to Form 1040 line 25b"; "the code is structurally about reclassifying"; "These are conceptually distinct" (`be:microservices/Line1WageComputations.java:234`, `:913`, `:1015`; `be:microservices/TaxReturnComputeService.java:3827`, `:13528`; `be:microservices/CapitalGainLossComputations.java:216`).
  - The app described as limited: "This application currently applies the chosen method to the AGGREGATE of all the {…}'s pension entries, which is correct for the common single-annuity case but produces an APPROXIMATE Form 1040 Line 5b ..." (PENSION_BASIS_RECOVERY_PER_ANNUITY_LIMITATION, `be:microservices/TaxReturnComputeService.java:21939`); "the application" / "the app" 29 times in flags.
  - Ids instead of words: the checklist shows `m.flag.message || m.flag.code` (`forms/form-your-checklist.component.ts:178`) and the compute dialog shows "{…}. Unspecified issue" (`components/app.topbar.ts:348`), so a flag without a message shows its code (for example FORM_5329_BOTH_SPOUSES) or nothing useful. 95 emission sites build the message away from the constructor and could not be checked here.
  - Law in the sentence: "Per IRC §1372, more-than-2% S corporation shareholder-employees are treated as partners for fringe-benefit purposes, which disqualifies them from the IRC §137 adoption-assistance exclusion." (`be:microservices/Line1WageComputations.java:1605`). "Per ..." opens a clause in 26 messages; 216 messages cite a section, regulation or notice.
- Good news from the scan: no camelCase field names, snake_case names, form ids or migration numbers were found in the 1,140 rebuilt messages (one borderline hit).
- Suggested direction: name people by first name, rows by what the user typed ("the payment from Sunrise Care"); never mention the app's internals; never show a code.

### L-30 Fear as an argument
- Kind: Tone / Trust | Severity: Medium
- What the user sees: "The IRS would catch the gap via a CP-2000 document-matching notice (their copy of the W-2 reports less than the return)." (`be:microservices/Line1WageComputations.java:234`); "IRS document matching may compare line 4 against the IRA custodian's Form 5498 report and issue a CP2000 notice." (`be:microservices/TaxReturnComputeService.java:19112`); "The IRS can adjust the Line 5b taxable amount on examination (back tax + interest + 20% accuracy-related penalty under Internal Revenue Code §6662 if material)." (`:21939`); on screen: "If the IRS finds a difference from the Forms ..." (CP2000, 8 notes, e.g. `forms/form-dividend-income-spouse.component.ts:268`); "Without a dollar amount, the rollover disclosure on Line 5c is unsupported and the IRS will flag the apparent unaccounted-for portion." (`forms/form-pension-annuity-income-taxpayer.component.ts:494`). Penalty / audit / fraud words: 130 in UI texts, 29 in flags; "CP2000" / "CP-2000" 12 texts.
- Why it hurts: an anxious filer reads "20% penalty" and stops. The reason to fix an entry is that it is wrong, not that the IRS will find it.
- Suggested direction: say what is wrong and how to fix it; keep consequences for the few cases where the user must choose to accept a risk.

### L-31 UI error messages: the most common ones give no next step
- Screen(s): all personal screens (107 / 104), all statement screens (51), 44 tax-return previews.
- Kind: Language / UX | Severity: Medium
- What the user sees: "Unable to load saved data." (107 screens), "Unable to save right now." (104), "Save failed" (51), "This screen was reset." (93), "Failed to fetch template (HTTP {…})", "Failed to fetch field map (HTTP {…})" (`forms/form-tax-return-4952.component.ts:446`), "Profile save failed (HTTP {…})." (`account/account-dialog.component.ts:526`), "reCAPTCHA verification failed. Please try again." (`account/account-dialog.component.ts:636`), "We could not compute your return this time. Please choose Compute return again in a minute." (`components/app.topbar.ts:315` - this one is good). Of 163 distinct validation / error texts, 90 carry an instruction, 18 are generic failures, 11 use technical words.
- Why it hurts: "Unable to save right now" on a tax return leaves the user not knowing whether the last 20 minutes are lost.
- Suggested direction: "We could not save. Your answers are still on this screen - try Save again in a minute." / "We could not load your saved answers. Reload the page."

### L-32 Field-level validation is good but thin
- Kind: UX | Severity: Low
- What the user sees: clear, specific lines such as "Enter a date on or before {…}." (`utils/id-validation.ts:114`), "Select US address or Foreign address." (`forms/form-address-taxpayer.component.ts:74`), "Upload a PDF, PNG or JPG file." (`forms/form-prior-year-1040.component.ts:456`), and the save summary "Saved. Still to answer before the return can be computed: {…}." (37 screens). Only 305 validation texts exist for 1,617 controls counted in personal-screen markup; the rest of the checking arrives later as flags, in the heavier language of L-26.
- Suggested direction: move the simple "missing / impossible value" flags to the field, in this style.

## H. Sidebar item names

298 item definitions in `shell/shell.component.ts:956-1195` and the Tax Return builder; 210 distinct names. Sections: "Get started", "Statements", "Incomes", "Deductions", "Applications", "Personal", "Tax Return" (`shell/shell.component.ts:1439-1452`).

| Section | Distinct names | With a form or schedule number | Only a form or schedule number | Mean words |
|---|---|---|---|---|
| Get started | 5 | 1 | 0 | 2.4 |
| Personal | 8 | 0 | 0 | 1.9 |
| Incomes | 39 | 15 | 0 | 3.3 |
| Deductions | 34 | 30 | 0 | 5.4 |
| Applications | 9 | 3 | 0 | 4.0 |
| Tax Return | 115 | 115 | 115 | 2.4 |

### L-33 Tax Return: 115 items named only by number
- Screen(s): Tax Return section, every person tab.
- Kind: Language | Severity: **High**
- What the user sees: "Form 172", "Form 461", "Form 982", "Form 4547", "Form 5074", "Form 6198", "Form 8689", "Form 8958", "Schedule 3-A", "Schedule A (Form 4136)", "Form 4137 (Family Head)" ... (`shell/shell.component.ts:1192-2230`). The preview screens themselves do carry the title ("Form 8958 — Allocation of Tax Amounts Between Certain Individuals in Community Property States").
- Why it hurts: the owner wants only the relevant forms, Form 1040 first. Even a short list of bare numbers tells a non-expert nothing about why a form is in their return.
- Suggested direction: "<plain name> - Form N", e.g. "Your tax return - Form 1040", "Extra income and adjustments - Schedule 1", "Sales of shares and property - Schedule D", "Health savings account - Form 8889"; one line under the name saying why it is included ("because you entered an HSA").
- Shared by: 115 names.

### L-34 Section names
- Kind: Language | Severity: Medium
- What the user sees and a verdict:
  - "Statements" - unclear. It holds Forms W-2, 1099, 1098, K-1. Elsewhere "statement" means a page attached to the return. Proposal: "Tax forms you received".
  - "Incomes" - not English (income is not counted), and 12 of its 39 items are not income ("Adoption expenses", "Child and dependent care", "HSA (Form 8889)", "Income adjustments", "Other tax items", "Depreciable assets", two "recapture" items, "Household employees", "Self-employment tax options"). Proposal: "Income".
  - "Deductions" - 24 of its 34 items are credits. Proposal: "Deductions and credits".
  - "Applications" - unclear; reads like software. It holds payments, refund details, an extension and special claims. Proposal: "Payments, refund and other requests".
  - "Personal" - partly clear. Proposal: "About you".
  - "Tax Return" - clear.
  - "Get started" - clear; inside it "Select statements" and "Select tax scenarios" are system words.

### L-35 Every Incomes / Deductions / Applications / Personal name, with a verdict
Verdict for a filer who is not a tax person: Clear = knows what is behind it; Partly = recognises the topic but not whether it applies; Unclear = would not know. Counts: Clear 23, Partly 34, Unclear 38 of 95 names.

| Section | Name today | Verdict | Plainer name (proposal) |
|---|---|---|---|
| Get started | Your checklist | Clear |  |
| Get started | Last year 1040 | Partly | Last year's tax return |
| Get started | Prior-year carryovers | Unclear | Amounts carried over from last year |
| Get started | Select statements | Partly | Tax forms you received (W-2, 1099 ...) |
| Get started | Select tax scenarios | Unclear | What happened this year |
| Personal | Identification | Partly | About you (name, SSN, birth date) |
| Personal | Address | Clear |  |
| Personal | Filing status | Partly | Marital and filing status |
| Personal | Dependent | Partly | Children and other dependents |
| Personal | Own children | Unclear | This dependent's own children |
| Personal | Digital assets | Partly | Crypto and digital assets |
| Personal | Presidential election campaign | Partly | $3 election fund question |
| Personal | Third party designee | Unclear | Let someone talk to the IRS for you |
| Incomes | Employment | Clear | Job income (wages) |
| Incomes | Tips | Clear |  |
| Incomes | Medicaid waiver payments | Unclear | Pay for caring for someone at home (Medicaid waiver) |
| Incomes | Uncollected Social Security | Unclear | Paid as a contractor but really an employee |
| Incomes | Combat pay | Clear |  |
| Incomes | Child and dependent care | Partly | Child care and dependent care costs (not income) |
| Incomes | Adoption expenses | Clear | (not income - sits under Incomes) |
| Incomes | Other earned income | Unclear | Other pay from work (strike pay, disability pay ...) |
| Incomes | Interest income | Clear | Bank and bond interest |
| Incomes | Dividend income | Clear | Dividends |
| Incomes | IRA income | Partly | IRA withdrawals |
| Incomes | Pension withdrawals | Clear | Pensions and annuities |
| Incomes | Social Security benefits | Clear |  |
| Incomes | Capital gain/loss | Partly | Sales of shares, crypto, home or other property |
| Incomes | Installment sales (Form 6252) | Unclear | Sales paid to you over several years |
| Incomes | Other incomes | Partly | Other income (prizes, gambling, jury pay ...) |
| Incomes | Rental & royalty income | Clear | Rental and royalty income |
| Incomes | Business income (Schedule C) | Partly | Self-employment and business income |
| Incomes | Farm income (Schedule F) | Clear | Farm income |
| Incomes | Farm income averaging (Schedule J) | Unclear | Spread farm income over 3 earlier years |
| Incomes | Farm rental (Form 4835) | Partly | Farmland rented out for a share of the crop |
| Incomes | Self-employment tax options | Unclear | Self-employment tax: special cases |
| Incomes | Depreciable assets (Form 4562) | Unclear | Business equipment, vehicles and buildings |
| Incomes | Business property sales (Form 4797) | Partly | Sale of business or rental property |
| Incomes | Like-kind exchanges (Form 8824) | Unclear | Property swapped for similar property |
| Incomes | Business casualties and thefts (Form 4684) | Partly | Business property damaged, destroyed or stolen |
| Incomes | Income adjustments | Unclear | Deductions everyone can take (student loan interest, IRA, alimony ...) |
| Incomes | HSA (Form 8889) | Partly | Health savings account (HSA) |
| Incomes | Archer MSA / LTC (Form 8853) | Unclear | Medical savings account and long-term care insurance payouts |
| Incomes | Foreign income | Clear | Income earned while living abroad |
| Incomes | Income earned in a US territory | Clear |  |
| Incomes | Tax treaty positions (Form 8833) | Unclear | Tax treaty claims |
| Incomes | Lump-sum distributions | Unclear | Whole retirement plan paid out at once (born before 1936) |
| Incomes | Other tax items | Unclear | Other taxes you may owe (rare) |
| Incomes | Low-income housing credit recapture (Form 8611) | Unclear | Pay back a low-income housing credit |
| Incomes | Mortgage subsidy recapture (Form 8828) | Unclear | Sold a home bought with a subsidized mortgage |
| Incomes | Household employees (Schedule H) | Partly | Nanny, cleaner or other home help you pay |
| Incomes | Child's int. & dividends | Unclear | Report your child's interest and dividends on your return |
| Incomes | Kiddie income | Unclear | Child's investment income |
| Deductions | Standard or itemized deductions | Partly | Deductions: standard or itemized (mortgage, taxes, gifts, medical) |
| Deductions | Additional deductions (Schedule 1-A) | Unclear | Tips, overtime, car loan interest and age 65+ deductions |
| Deductions | Noncash charity (Form 8283) | Partly | Goods given to charity |
| Deductions | Business interest limit (Form 8990) | Unclear | Limit on business loan interest |
| Deductions | Self-employed health insurance and retirement plans | Clear |  |
| Deductions | Home office (Form 8829) | Clear | Home office |
| Deductions | Education credits (Form 8863) | Clear | College and education credits |
| Deductions | Home energy credits (Form 5695) | Clear | Home energy credits |
| Deductions | Homebuyer credit repayment (Form 5405) | Partly | Repay the 2008 first-time homebuyer credit |
| Deductions | Suspended passive losses (Form 8582) | Unclear | Rental or business losses saved from earlier years |
| Deductions | General business credit (Form 3800) | Unclear | Business credits (carried over or from a K-1) |
| Deductions | Credit for the elderly or disabled (Schedule R) | Clear | Credit for age 65+ or disabled |
| Deductions | Investment interest (Form 4952) | Unclear | Interest on loans used to invest |
| Deductions | Prior-year minimum tax credit (Form 8801) | Unclear | Credit for alternative minimum tax paid before |
| Deductions | Clean vehicle credit (Form 8936) | Clear | Electric / clean vehicle credit |
| Deductions | Electric vehicle credit (Form 8834) | Unclear | Older electric vehicle credit (carried over) - clashes with Clean vehicle credit |
| Deductions | Alternative fuel vehicle refueling credit (Form 8911) | Partly | Home EV charger / fuel pump credit |
| Deductions | Credit for tax credit bonds (Form 8912) | Unclear | Credit from special bonds |
| Deductions | Fuel tax credit (Form 4136) | Partly | Fuel used off-road (farm, boat, business) |
| Deductions | Clean hydrogen production credit (Form 7210) | Partly | (business only - group under Business credits) |
| Deductions | Carbon oxide sequestration credit (Form 8933) | Unclear | (business only - group under Business credits) |
| Deductions | Advanced manufacturing production credit (Form 7207) | Unclear | (business only - group under Business credits) |
| Deductions | Small employer retirement plan credits (Form 8881) | Partly | (business only) Credit for starting an employee retirement plan |
| Deductions | Credit for increasing research activities (Form 6765) | Partly | (business only) Research credit |
| Deductions | Disabled access credit (Form 8826) | Partly | (business only) Credit for making a business accessible |
| Deductions | Empowerment zone employment credit (Form 8844) | Unclear | (business only; ended 2025) |
| Deductions | Small employer health insurance credit (Form 8941) | Partly | (business only) Credit for paying employee health insurance |
| Deductions | Mortgage interest credit (Form 8396) | Partly | Mortgage credit certificate |
| Deductions | District of Columbia homebuyer credit (Form 8859) | Partly | DC first-time homebuyer credit (carried over) |
| Deductions | Premium tax credit (Form 8962) | Unclear | Health insurance from HealthCare.gov (Marketplace) |
| Deductions | Qualified business income deduction | Unclear | 20% deduction for business owners |
| Deductions | Foreign tax credit (Form 1116) | Partly | Tax paid to another country |
| Deductions | Retirement savings credit (Form 8880) | Clear | Credit for saving for retirement |
| Deductions | Earned income credit | Partly | Earned income credit (for workers with lower income) |
| Applications | Missing or wrong W-2 or 1099-R (Form 4852) | Clear | Missing or wrong W-2 or 1099-R |
| Applications | Extension of time | Partly | More time to file |
| Applications | Estimated tax payments | Partly | Tax you already paid during the year |
| Applications | Credits after disallowance | Unclear | The IRS denied a credit before |
| Applications | Other payments / credits | Unclear | Other payments and rare credits |
| Applications | Injured spouse (Form 8379) | Unclear | Protect your share of a joint refund |
| Applications | Foreign assets (Form 8938) | Partly | Accounts and assets held abroad |
| Applications | Child Tax Credit settings | Unclear | Child tax credit: special cases |
| Applications | Refund and amount owed | Clear | Your refund or payment (bank details) |

- Kind: Language | Severity: **High** for the 38 Unclear names (they decide whether a user finds the right screen at all).
- Patterns: (1) 49 of 95 names carry a form or schedule number and for several the number is most of the meaning ("Installment sales (Form 6252)", "Tax treaty positions (Form 8833)"); (2) IRS nouns: "recapture" (2), "disallowance", "designee", "passive", "carryovers", "positions", "qualified business income"; (3) abbreviations: "Archer MSA / LTC", "Child's int. & dividends", "HSA"; (4) two names that sound the same: "Clean vehicle credit (Form 8936)" and "Electric vehicle credit (Form 8834)"; "Farm income" / "Farm income averaging" / "Farm rental"; "Other earned income" / "Other incomes" / "Other tax items" / "Other payments / credits"; (5) nine business-only credits sit in the same flat list as "Education credits".
- Suggested direction: plain name first; form number as a small suffix or not at all; group rare business credits under one "Business credits" item.

## I. Tone

| Pattern | UI texts | Flag messages | Of the UI ones, in labels / buttons |
|---|---|---|---|
| "must" (any) | 238 | 56 | 3 |
| "you must / need to / have to / should" | 34 | 14 | 1 |
| "cannot / can't / may not / not allowed / not eligible" | 603 | 163 | 10 |
| "invalid / wrong / incorrect / error / failed" | 211 | 28 | 18 |
| "You answered / You entered / You said / You chose / You left / You did not" | 67 | 122 | 6 |
| "please" | 109 | 1 | 1 |
| "sorry / unfortunately / oops" | 0 | 0 | 0 |
| penalty / audit / fraud words | 130 | 29 | 20 |
| "not supported / out of scope / not handled" | 10 | 2 | 0 |
| "tax professional / advisor / preparer" | 12 | 3 | 3 |

### L-36 Capital letters for emphasis
- Kind: Tone | Severity: Medium
- What the user sees: 32 distinct texts shout a word: "Does NOT count" (sub-section title, `forms/form-adoption-expenses.component.html:446`); "Amount NOT subject to the additional tax (exempt portion)" (label, `forms/form-ira-income-spouse.component.ts:1178`); "... AND Did you pay more than half the cost ..." (label, `forms/form-childcare-expenses.component.html:59`); "Enter the number of MONTHS this year ..." (`forms/form-pension-annuity-income-taxpayer.component.ts:1009`); flags: "the same dollars would appear on BOTH Line 1a (via the W-2) AND Line 1d", "applies ONLY when you received BOTH", "NOT on Form 1040 line 1d", "ATTRIBUTES stock", "must equal YOUR SHARE", "with NO 2%-of-AGI floor" (`be:microservices/Line1WageComputations.java:129`, `:234`, `:913`; `be:microservices/ScheduleAComputations.java:1008`, `:1046`). Also option "AMENDED" and "Bought at different times (VARIOUS)".
- Suggested direction: bold one word if needed; never capitals.
- Other all-caps words found are acronyms, mostly never spelled out on the screen where they appear: PTEP 33, FUTA 15, QMID 12, FEMA 10, CREB 8, QSML 8, SHOP 8, CUSIP 7, QZAB 6, MSRP 6, LUST 4, QLAC 4, SALT 4.

### L-37 Negative questions and stacked negatives
- Kind: Language | Severity: Medium
- What the user sees: 34 Yes/No questions contain a negative, so "Yes" is ambiguous: "Was all the money not used for medical costs paid out after the account owner turned 65, became disabled or died?" (`forms/form-hsa.component.ts:107`); "Was the foreign country told that this person isn't a resident there, and does it charge no income tax because of that?" (`forms/form-foreign-earned-income.component.ts:95`); "Did your spouse have no gross income, not file a return, and not qualify as anyone's dependent?" (`forms/standard-deductions/sd-standard.component.ts:62`). 199 distinct texts stack two or more negatives in one clause (11 labels, 76 flags, 112 notes and help): "Net section 1231 losses of {…}-{…} on returns not prepared here, not yet recaptured" (`forms/form-business-property-sales.component.ts:280`); "The deduction taken last year is not the carryover - the carryover is the loss NOT yet used" (`be:microservices/CapitalGainLossComputations.java:433`); "These proceeds are not in box 1f and are not a Form 8949 sale, so they are not on the return yet." (`be:microservices/DigitalAsset1099Da.java:133`).
- Suggested direction: ask the positive ("Was every withdrawal used for medical costs?"); split three-part questions into three.

### L-38 "You answered ...", "You entered ..." - the message starts with what the user did
- Kind: Tone | Severity: Low
- What the user sees: 122 uses in flags, 67 in UI texts: "You answered Yes to 'Has your tax professional or a specific IRS instruction told you to add a special note next to your pension income?' for {…} but left both 'Note text' and 'Amount associated with this note (if any)' blank." (PENSION_WRITE_IN_CODE_REQUIRES_TEXT); "You answered No, but qualified (nontaxable) amounts are entered above. The return will be blocked when computed ..." (`forms/form-medicaid-waiver-taxpayer.component.ts:482`); "You elected Internal Revenue Code §962 ... AND left the inclusion on ..." (`be:microservices/Schedule1Computations.java:253`).
- Why it hurts: it is accurate, but it reads as an accusation and delays the point. It is not harsh - there is no "invalid" or "illegal" aimed at the user - so this is polish.
- Suggested direction: start with the problem ("Two answers do not match: ..."), then the fix. "The return will be blocked" becomes "You will need to fix this before we can calculate".

### L-39 Politeness and voice are uneven
- Kind: Consistency | Severity: Low
- What the user sees: "please" 109 times in UI texts and once in 1,140 flags; "we" 239 times in the UI and 8 times in flags (flags speak as "the app" / "the application" / "this return"); two "Heads-up:" warnings (`forms/form-ira-income-taxpayer.component.ts:220`); one exclamation mark in the whole product ("Thanks for signing up!", `messages/messages-dialog.component.ts:27`); worked examples with named people ("Example: Maria, age 62, took $10,000 from her traditional IRA ...", `forms/form-ira-income-taxpayer.component.ts:928`) on one screen only; "Most people answer No." on 10 hints - a helpful pattern used on few screens; "(rare)" on 7.
- Suggested direction: one voice sheet: we / you, no "please" in errors, "Most people answer No" and "(rare)" as standard hint patterns for every gate question, named examples as a standard help element.

### L-40 What is already good
- No shouting punctuation, no "oops", no jokes, no TODO or debug text in user strings (0 found), no gendered pronouns outside 3 named examples.
- Good plain questions exist and can be the model: "Did this employer pay your spouse as a contractor — for example, by giving a Form 1099-NEC (Nonemployee Compensation) ... instead of a Form W-2 (Wage and Tax Statement)?"; "Does your Social Security card say \"Not valid for employment\"?"; "Did you give to charity in 2026?".
- The unsaved-changes dialog is a model of the three-part message: "You have changes on this screen that are not saved. Save them before you go, leave without them, or stay here." with buttons "Stay" / "Leave" / "Save" (`components/unsaved-changes-dialog.component.ts:19-27`).
- Save-time guidance: "Saved. Still to answer: {…}." tells the user what is left without blocking.

## Findings by severity

High 11 (L-01, L-04, L-06, L-09, L-11, L-21, L-26, L-27, L-33, L-35, L-41); Medium 17 (L-05, L-07, L-08, L-10, L-12, L-13, L-14, L-16, L-17, L-18, L-22, L-29, L-30, L-31, L-34, L-36, L-37); Low 10 (L-02, L-15, L-19, L-20, L-23, L-24, L-25, L-32, L-38, L-39). L-03 and L-28 are the worked rewrite lists and L-40 lists what is already good; they carry no severity of their own.

## Top 10

1. **Flag messages speak form-and-line language** (L-26, L-28): 84% name a form, 58% a line, median 49 words, grade 9.6. This is the text a blocked user must act on.
2. **The Tax Return list is 115 bare numbers** (L-33), and 38 of the 95 other sidebar names would not be understood (L-35).
3. **Form numbers are used as names** (L-04, L-06): 1,351 references in labels, titles and buttons; 488 labels mean nothing without the reference.
4. **Tax terms in labels with no plain meaning** (L-09): 2,627 hits of 109 terms; no shared glossary.
5. **A book of help** (L-21): 140,000 words behind 1,349 icons; help often exists because the label is a term or a line number.
6. **Reading level** (L-01): 46% of texts at grade 9+, 17% at 12+, 479 sentences of 45+ words.
7. **Who is "you"** (L-11): Family Head / taxpayer / primary / "side"; "Family Head" collides with "Head of household".
8. **Blocking and advisory flags without a clear next step** (L-27): 36 blocking; 296 advisory give no action and only 6 of those say nothing needs doing.
9. **One job, many words** (L-12, L-13, L-14): form / statement / screen; compute / figure / calculate; Clear / Remove / Delete / Reset; 91 "Add" variants; "Save as PDF" vs Print.
10. **Required / optional marking** (L-17): five conventions, none on 64 of 118 screens, the asterisk typed into the label text.

## What I did not cover

- Nothing was seen live. Whether a text is actually rendered, and in which state, is inferred from source. Strings in TypeScript are classified by variable name and shape; some "labels" are list-row captions or fragments, and some user-visible strings assembled from many small pieces were missed or split.
- The printed text of the frozen forms (statement boxes, tax-return previews) was excluded on purpose; a few fragments of it leaked into the tax-return notes count (Form 4562 / 2106 column text).
- Help files shared by a taxpayer and a spouse screen are counted once, under the taxpayer screen; the spouse screen then shows 0 help words in `screen_inventory.csv`. The "no help" count per screen is therefore not reliable and was not used.
- Field counts cover controls written in markup. Screens that render rows from a TypeScript list (Business income, Farm income, Other incomes, Standard or itemized deductions with its sub-components) have more fields than the inventory shows.
- 95 flag emission sites whose message is built outside the constructor call, and messages produced by helper methods with computed text, were not graded. Run-time values inside messages are shown as `{…}`, so a message can read better or worse with real values.
- `capital-statement-configs.ts` holds 1,098 machine-generated help lines of the form 'Enter the value printed for "Page1 0 Left Col 0 F1 7 0" on Schedule K-1 (Form 1065).' for ten forms that the shell does not offer in the picker (4684, 4797, 6252, 6781, 8824, 2555, 1099-DA, three K-1s). I treated them as unreachable; if any of those configs is ever switched on, that text reaches the user. The reachable ones are in L-41, which itself needs a live check.
- `data/tax-scenarios.ts` has a `bookRef` field with internal notes ("Not covered in book (filing procedure); see Ch. 46 (46.2)", line 155). I did not confirm whether it is rendered.
- Reading grade is a formula, not a comprehension test; form numbers and place names inflate it. No real users were involved.
- The YAML intake specs, e-mail texts, the admin support dashboard wording, PDF export text and the IRS forms themselves were not reviewed. Spanish text on Form W-2PR was not assessed.
- The jargon patterns have known false positives (LLC, estate, conversion); the vocabulary counts are word counts, not sense counts ("form" is counted whatever it refers to).
- Rewrites are language proposals. None was checked against the IRS instructions for tax accuracy.
