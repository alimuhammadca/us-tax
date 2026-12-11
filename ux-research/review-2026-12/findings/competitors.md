# Competitor comparison - online consumer tax products (review 2026-12)

Written 2026-12-10. Analysis only. Nothing was signed up for, no personal data was entered anywhere, no competitor
product was operated. All web sources were read on 2026-12-10.

## 0. How to read this file

### Evidence labels (used on every claim that matters)

| Label | Meaning |
|---|---|
| **[V]** | Verified today from a named public source (URL given). |
| **[V-2nd]** | Read today, but only as a search-engine summary of the page or via a secondary site quoting it. The page itself refused automated reading. Treat as probably right, re-check before quoting to anyone. |
| **[K]** | My own prior knowledge of the product (how it behaved in the 2025 and 2026 filing seasons). NOT re-verified today. A person should confirm by looking at the product. |
| **[I]** | My inference or opinion. |
| **[Ours]** | From our own earlier desktop walk-throughs in `C:/us-tax/ux-research/` (TurboTax Deluxe 2024 desktop, H&R Block 2025 desktop). Desktop, not online. |

### Limits of this research (important)

- **Most vendor and review pages block automated reading.** FreeTaxUSA, TaxSlayer, H&R Block, NerdWallet, The College
  Investor, Money Crashers, Forbes Advisor, Kiplinger, omb.report all returned HTTP 403 / empty bodies. What I have from
  them is search-summary level ([V-2nd]). Pages that I did read in full: TurboTax Online pricing page, Cash App Taxes
  landing page, TaxAct "What's new", 1040.com pricing, two IRS Free File Fillable Forms pages, CNBC Select's roundup,
  the VWO speed study.
- **Reddit was not reachable.** No r/tax or r/personalfinance thread came back from search. User-voice evidence here is from
  Intuit's own community forum, ConsumerAffairs, Trustpilot, Sam's Club reviews and Teamblind. The well-known Reddit
  consensus ("use FreeTaxUSA, TurboTax upsells") is recorded as [K], not verified today.
- **No representative survey exists (that I could find) on how many users are hit by surprise fees.** The quantification
  in section 4.3 is built from regulator findings, published prices and counted review anecdotes, and says so.
- **Nobody operated the online products.** Screen-level detail about TurboTax Online, H&R Block Online, FreeTaxUSA,
  TaxAct, TaxSlayer and Cash App Taxes is mostly [K]. Before any design decision rests on one of those details, someone
  should look at the real screen (a free account with fictional data, never e-filed - the same method as our desktop studies).
- **Season mismatch.** Reviews are from the 2026 filing season (tax year 2025). TurboTax's pricing page already shows the
  tax-year-2026 product. Prices move weekly in season; every price below is a dated snapshot, not a fact to build on.

---

## 1. What we already have (summary, not redone)

Source: `README.md`, `cross-product-patterns.md`, `prior-year-import.md`, `turbotax-2024/ux-findings.md`,
`hrblock-2025/ux-findings.md`. Both studies are of the **desktop** programs, same fictional married household. [Ours]

The two desktop products share one skeleton, and it is the skeleton of the whole industry:

1. Tabs -> sections -> topics -> screens, with the refund / amount due always visible.
2. Each topic runs: gate question -> (import or type) -> follow-up questions per item -> list of what you entered -> result.
3. Each section ends on a summary. The return ends on a final review and a tax summary.
4. The interview is a layer on top of a forms engine. Both let you open the real form.

Reusable patterns already adopted as rules (`cross-product-patterns.md` section 3):

| # | Pattern | Best seen in |
|---|---|---|
| 1 | A "which of these apply to you?" **checklist scopes** a section; a **hub** (rows with status and amounts) is its home page | H&R Block scopes, TurboTax hubs |
| 2 | Result figure updates **after save**, never per keystroke; show the change the last answer caused | H&R Block |
| 3 | Three ways to explain the result: line-by-line waterfall, "why is my refund X" story naming the user's own documents, "you entered / you're allowed" | both |
| 4 | Validation ladder: format error at the field -> must-answer before leaving a topic -> conflict screen showing only the two fields that disagree -> two-tier final review (must fix / please check) | both |
| 5 | Missing facts are **asked for**, one per screen, not listed as errors | H&R Block |
| 6 | Never round or cap silently ("We can use $300 of this") | neither does it; our rule |
| 7 | Create a record on save; deletes can be undone | TurboTax |
| 8 | Name first, SSN last, with "why we ask" | TurboTax |
| 9 | Full-sentence answers for consequential choices ("No, I lived in Illinois all year") | TurboTax |
| 10 | Help in a side panel: glossary words, "What qualifies / what doesn't", "What if..." | H&R Block |
| 11 | Statement owner choice includes "Both" | H&R Block |
| 12 | No upsell, no fake progress bars, no celebration screens that overclaim | neither; our rule |

Prior-year import (`prior-year-import.md`): both start by offering last year's return, both accept a competitor's file, both
let you skip, both force a review of what was read. A PDF gives only name / address / filing status / SSN / AGI /
dependents / bank; neither reads a scan or a photo; neither lets you import into a return already started. We already
planned to beat them on all three.

What those studies could **not** tell us, and this file adds: the online products, the price and upsell experience (the
desktop programs are bought up front), the low-cost and free competitors, and the two government products.

---

## 2. Products

### 2.1 TurboTax Online (Intuit)

Sources: https://turbotax.intuit.com/personal-taxes/online/ (read in full, shows the tax-year-2026 product);
NerdWallet review https://www.nerdwallet.com/p/reviews/taxes/turbo-tax [V-2nd]; CNBC Select
https://www.cnbc.com/select/best-tax-software/ (updated 2026-04-16); Intuit community threads under
https://ttlc.intuit.com/community/ ; FTC order https://www.ftc.gov/system/files/ftc_gov/pdf/d09408_commission_opinion_redacted_public.pdf
and NPR https://www.npr.org/2024/01/23/1226291903/turbotax-intuit-ftc-free-services ; ConsumerAffairs
https://www.consumeraffairs.com/computers/intuit_turbotax.html ; PCMag title via mirror [V-2nd].

- **First impression / sign-up.** Headline "Taxes done right, with options that fit you". Every tier's button says "Start
  for free"; **no dollar price is printed for the do-it-yourself tiers on the pricing page** - "prices are determined at
  print or e-file". [V] Three columns of choice before you start: Do It Yourself / Expert Assist / Expert Full Service, each
  with sub-tiers (Free, Deluxe, Premium). [V] So the first decision a non-tax person faces is a product-tier decision
  they cannot make. [I]
- **Navigation.** Interview, one question per screen with "Learn more" links [V-2nd]. Left menu (Tax Home, Documents,
  Federal with Income / Deductions / Review, State, File) and you can jump back to finished sections [V-2nd]. Opening
  tile picker ("select what applies to you this year" - job, kids, home, investments...) that both tailors the interview
  and picks the tier; section hubs with Start / Revisit rows [K, matches Ours].
- **Hiding what does not apply.** Tile picker up front, then a short "common" list per section with the rest behind
  "show more" [K].
- **Import.** "Snap & import docs", upload, and "may be able to import them directly from your employer or your
  financial institutions" [V]. Prior-year transfer from own account; competitor PDF import [K, Ours for desktop].
- **Refund meter.** Always visible, federal and state [K]. Desktop version recomputes per keystroke and shows nonsense
  mid-typing [Ours].
- **Review.** "CompleteCheck scans the return before filing" [V]; one issue per screen with only the offending field [Ours].
- **Forms / PDF.** Tax Tools -> Print Center -> "Print, save or preview this year's return"; options run from "just my
  return" to "include government and TurboTax worksheets"; output is **one combined PDF** [V, Intuit community]. **You
  must pay before the first PDF** [V, Intuit community expert]. Online has no forms-editing mode (desktop only) [K].
- **Help.** "TurboTax Intelligence" AI answers in the flow [V]; context help, chat, navigation outline (PCMag spec list)
  [V-2nd]; human help is the paid Expert Assist tier - phone, chat, one-way video [V].
- **Price presentation / upsell.** NerdWallet: Deluxe $69 + $59 per state; Intuit's own Deluxe page: $79; Free Edition
  covers "about 37%" of filers [V-2nd]. Adding investment income in Free triggers an upgrade pop-up [V-2nd]. CNBC lists
  "may push upgrades" as a con and "priciest of the group" [V]. Review anecdotes: the "Max" add-on offered again after
  being declined five times; four separate audit-protection screens at final review; charged for Deluxe after declining
  [V-2nd, single anecdotes]. Paying the fee out of the refund costs a further ~$40 [V, CNBC]. Refund advance loan and
  "File now, pay later" are marketed on the pricing page [V].
- **Trust cues.** 4.7/5 from 199,241 reviews (own site), IRS e-file and TRUSTe badges, "bank-grade security", four
  named guarantees, "#1 best-selling" [V]. Against that: FTC final order (Jan 2024) found the "free" advertising
  deceptive [V]; Trustpilot about 1.6/5 from 741 reviews [V-2nd].
- **Accessibility.** No current statement found today. Our desktop study found unnamed controls and focus problems [Ours].
- **Visual.** White, generous spacing, one big question per page, large rounded buttons, friendly illustrations, teal/blue
  accent [K]. Lowest density of all products [K].
- **Praised.** Easiest to use (NerdWallet "best for ease of use"; PCMag "exceptional user experience") [V-2nd]; imports.
- **Hated.** Price, forced upgrades, add-on nagging, can't see forms until paid [V-2nd and V].

### 2.2 H&R Block Online

Sources: NerdWallet https://www.nerdwallet.com/blog/taxes/hr-block-review [V-2nd]; H&R Block help
https://www.hrblock.com/tax-center/support/software/while-filing-software-return/photo-capture/ [V-2nd];
FTC https://www.ftc.gov/news-events/news/press-releases/2024/11/ftc-action-stops-hr-blocks-unfair-downgrading-practices-deceptive-promises-free-filing ;
Kiplinger https://www.kiplinger.com/taxes/ftc-orders-h-and-r-block-to-revamp-practices-and-pay-millions ; CNBC (as above).

- **First impression.** Four tiers named by the forms a return needs (Free, Deluxe, Premium, Self-Employed) [V-2nd].
  The clearest upgrade push is at the very start: "do it yourself or work with a tax pro?" [V-2nd]. Free tier is
  disclosed as covering about 52% of filers [V-2nd] (a disclosure the FTC order requires).
- **Navigation.** Interview with section tabs; you can move between sections [K]. Desktop sibling uses checklist
  gateways ("which of these did you have?") that decide which topics you then see [Ours].
- **Import.** Photo of the W-2: they text you a link, "no app required", then "confirm the data ... to make sure it's
  all correct" [V-2nd]. "Just upload last year's return (Form 1040) or we can securely transfer it for you" [V-2nd].
- **Refund meter.** Present; the desktop one updates when you leave a topic and shows the last change [Ours].
- **Review.** Desktop "Accuracy Review" in two tiers (must fix / verify) painted on the real form [Ours]. Online: [K] similar.
- **Help.** AI Tax Assist and unlimited chat on paid tiers only; a human review of the return costs extra ($65-$95
  depending on tier) [V-2nd, CNBC and Money Crashers].
- **Price.** Deluxe $65, Premium $105, Self-Employed $130, state $49 each (2025 returns) [V-2nd]. A running price
  preview you can open during the flow [K - not found in today's sources; verify].
- **Upsell / regulator.** FTC (final Jan 2025): $7 million; customers who wanted a cheaper tier had to contact support
  and **had their entered data wiped**; must stop deleting data on downgrade by the 2026 season; must disclose in "free"
  ads how many qualify [V]. Review sites: "pricing that rises steeply once you move past the free tiers" [V-2nd].
- **Trust.** 4.3/5 from about 495,000 reviews (own site) [V-2nd]; office network as a safety net [V].
- **Accessibility.** The only competitor with a legal history here: 2013 NFB / Department of Justice consent decree
  requiring WCAG 2.0 AA on web and apps https://archive.ada.gov/hrb-cd.htm ; support page recommends JAWS + Firefox [V-2nd].
- **Visual.** Green brand, more text per screen than TurboTax, denser forms-like entry pages [K, Ours for desktop].
- **Praised.** Free tier is wider than TurboTax's; human help available; "a tad more user-friendly than TurboTax" [V-2nd].
- **Hated.** Price jumps; pro review as a paid extra; the downgrade trap (now regulated) [V].

### 2.3 FreeTaxUSA (TaxHawk)

Sources: US News, SmartAsset, CNBC Select, Money.com, The College Investor (all [V-2nd] - every direct page refused);
accessibility statement https://www.freetaxusa.com/accessibility/ [V-2nd]; VWO study via
https://azbigmedia.com/business/free-tax-filing-websites-are-better-than-paid-websites-scores-57-more-in-ux-study/ [V];
Teamblind thread https://www.teamblind.com/post/freetaxusa-vs-turbotax-gtmq1k1p [V-2nd].

- **First impression.** One sentence carries the whole offer: federal is free for every situation, state is $15.99
  (some sources $14.99) [V-2nd]. Tiers exist (Basic, Premium, Investment, Self-Employed) but all are $0 federal - they are
  labels for the picker, not prices [V-2nd]. Fastest landing page of 12 tested: 0.9 s mobile load, score 97.3/100 vs
  TurboTax 67.4 and H&R Block 56.6 [V] (a speed test, not a usability test).
- **Navigation.** "Linear, step-by-step wizard ... feels dated next to TurboTax and H&R Block"; "fairly simple to
  navigate if you're comfortable with taxes"; question-and-answer with section summaries [V-2nd]. Top menu bar
  Personal -> Income -> Deductions/Credits -> Misc -> Summary -> State -> Final Steps, every item clickable at any time;
  each section opens with a "common" checklist and then a hub listing every topic with its amount [K].
- **How it asks.** Several related questions per page, plain Yes/No, form-box labels on statement screens, small "?"
  help links; far more words per page than TurboTax and almost no pictures [K].
- **Import.** Prior-year return from TurboTax / H&R Block / TaxAct as PDF [V-2nd]. Money.com lists "can't upload tax
  forms" as a con; another source says "No more manual form entry!" for 2026 - **conflicting, unresolved** [V-2nd].
- **Refund meter.** Present, top of page [K].
- **Forms / PDF.** "Download a printable copy of your forms any time", "free PDF copy of your tax return" [V-2nd].
  Return viewable before paying, with the real 1040 [K - this is a major reason users trust it; verify].
- **Help.** Help text is "very basic, almost crude, in its design" [V-2nd]. Deluxe (priority support + live chat) and Pro
  Support (a tax professional, phone, screen share; $44.99 early in season, $64.99 later) are the paid extras [V-2nd].
- **Upsell.** Offered once near the end (Deluxe, Pro Support, audit defense), declinable in one click [K]. "TurboTax
  without all the upsells" [V-2nd, forum].
- **Accessibility.** Self-declared WCAG 2.1 AA [V-2nd].
- **Visual.** Plain: white pages, blue links, standard form controls, small type, high density, no illustration [K].
- **Praised.** Price honesty, covers complex returns at $0, no nagging; Kiplinger and College Investor "best overall"
  2026 [V-2nd].
- **Hated.** Dated look, mostly manual typing (pain for many stock sales), thin help, no phone support unless paid [V-2nd].

### 2.4 TaxAct

Sources: https://www.taxact.com/whats-new (read in full, 2026 season); NerdWallet / Kiplinger / SmartAsset / Trustpilot [V-2nd]; CNBC [V].

- **Navigation.** "Simplified left-side navigation keeps tools and key sections easy to find"; "personalized dashboards
  show completed and pending items" [V]. Interview with free jumping; bookmarks to flag a screen to come back to [K].
- **Import.** "Drag. Drop. Done." for W-2, consolidated 1099 and **last year's 1040**; phone photo capture in the app [V].
- **Help.** "TaxAct Intelligence": "plain-language answers, find the right screens, upload documents" [V] - note "find
  the right screens": the AI is being used as **navigation**, not only as explanation. Xpert Assist human help $45-$60 [V-2nd].
- **Price.** Deluxe $59.99, Premier $99.99, Self-Employed $109.99, **plus $64.99 per state** - the state costs more than
  the federal Deluxe [V-2nd]. Pay-from-refund fee $54 [V]. Running "$55 total" and "$70 total" flat offers for new
  customers at points in the year [V, V-2nd] - evidence that flat pricing is what attracts switchers [I].
- **Trust.** 4.4 stars / 32,930 reviews (own site); $100,000 accuracy guarantee [V].
- **Praised / hated.** Cheaper than the big two, good for itemizers; Trustpilot themes are hidden fees and "less
  user-friendly over time" [V-2nd].

### 2.5 TaxSlayer

Sources: NerdWallet https://www.nerdwallet.com/blog/taxes/taxslayer-review , College Investor, FinanceBuzz, Trustpilot (all [V-2nd]); CNBC [V].

- **Model.** Interview, "you can skip around pretty easily"; "guided navigation through every section" [V-2nd].
- **Price logic - the interesting part.** Tiers are priced by **how much help you want, not by which forms you need**:
  Classic has all forms; Premium adds a tax professional and priority phone / chat [V-2nd, V]. Classic $44.99 + $47.99
  state per NerdWallet; other sources lower [V-2nd]. This is the honest version of tiering: the user can tell which tier
  they need without knowing tax law. [I]
- **Free tier.** Capped at $100,000 income, no dependents [V].
- **Hated.** "Prices have quadrupled since 2020"; "clunky"; brokerage upload failures [V-2nd]. Pay-from-refund fee $39.99 [V].
- **Speed.** Landing page 7.1 s mobile load, score 59 [V].

### 2.6 Cash App Taxes (Block; formerly Credit Karma Tax)

Sources: https://cash.app/taxes (read in full); CNBC [V]; TechRadar, Money.com, Finder [V-2nd].

- **First impression.** "File your federal and state taxes for free." "100% free", "no hidden fees, charges, or
  surprises" [V]. But: you must install Cash App and verify a phone number to use it, even on a computer [V].
- **Desktop stance.** "Use a phone or computer to file in minutes" - phone is named first, computer is allowed [V].
- **Navigation.** Step-by-step, semi-guided; TechRadar con: "navigation can catch you out" [V-2nd].
- **Import.** Photo of W-2, then check the transcribed boxes; no brokerage import; "most data entered manually" [V, V-2nd].
- **Help.** No tax-professional help at all; free audit defense included [V].
- **Coverage gaps** (the cost of "free"): no multi-state or part-year state, no K-1, no foreign income, no
  underpayment-penalty calculation, minors, clergy [V-2nd]. Complaints cluster on exactly these edges [V-2nd].
- **Trust cues.** Authorized IRS e-file provider, "128-bit or higher encryption", two-factor, "12 million returns" [V].
- **Lesson.** Truly free and honest about price, but the user finds out about an unsupported situation late. [I]

### 2.7 IRS Direct File - status and design

Status sources: https://www.route-fifty.com/digital-government/2025/11/direct-file-wont-happen-2026-irs-tells-states/409322/ ;
CRS "The IRS Direct File Program" updated 2026-09-17 https://www.everycrsreport.com/reports/IF13314.html ;
https://www.cpapracticeadvisor.com/2025/11/05/irs-says-direct-file-wont-be-around-for-2026-filing-season/172448/ ;
satisfaction https://tax.thomsonreuters.com/news/most-direct-file-users-had-positive-experience-this-tax-season-irs-quietly-admits/ ;
screens https://omb.report/icr/202311-1545-006/doc/137921801 [V-2nd]; SSA blog https://www.ssa.gov/blog/en/posts/2024-04-02.html [V-2nd].

- **Status (verified, not assumed):** ran two seasons (2024 pilot, 12 states, 140,803 accepted returns; 2025, 25 states,
  roughly 300,000). **Suspended by Treasury in October 2025; not offered in the 2026 filing season; "no launch date has
  been set for the future".** The most recent official-grade source I found (CRS, 17 Sep 2026) still describes it as
  suspended. I found **no announcement of a return for the 2027 season** as of 2026-12-10 - but I also found no
  December 2026 statement either way, so treat "not coming back for 2027" as very likely, not confirmed. [V]
- **Why it still matters to us:** it is the best-liked tax interface on record. 94% of surveyed 2025 users rated it
  positively (90% in 2024), Net Promoter Score +80; users cited "ease of use, trustworthiness, and that it was free";
  86% said it raised their trust in the IRS [V]. (Only people who finished were surveyed.) Its users now need a home. [I]
- **Design, as documented.** Left-hand **checklist** with groups "You and your family", "Income", "Deductions and
  credits", "Your taxes", each with sub-steps and status markers; **one question per screen**; yes/no radios; an info
  icon per screen; **a summary at the end of every section** from which you can jump back to one answer and return;
  English and Spanish; live chat with IRS staff; later, import of some statements from the IRS account [V-2nd].
- **What it did not do:** itemized deductions, most business income, most states. It refused out-of-scope users at an
  eligibility checker before they typed anything (3.3 million started the checker, 423,450 logged in) [V].

### 2.8 IRS Free File Fillable Forms (the closest thing to today's TaxBeans)

Sources: https://www.irs.gov/e-file-providers/free-file-fillable-forms (updated 2026-10-26, read in full);
https://www.irs.gov/e-file-providers/free-file-fillable-forms-program-limitations-and-available-forms (updated 2026-09-11, read in full);
user guide Publication 5274 https://www.irs.gov/pub/irs-pdf/p5274.pdf [V-2nd, file too large to read directly].

- **Status:** "Free File Fillable Forms is now closed. Please check back January 2027." [V]
- **What it is, in the IRS's own words:** "electronic versions of IRS forms"; no interview; does not explain which tax
  benefits apply; "You must follow the official form instructions and do some calculations yourself"; "limited error
  checking"; federal only [V].
- **Navigation.** Pick forms from an "Add/View Forms" list ("My Tax Forms", scroll or search) [V, V-2nd]. The user must
  already know which forms they need [V].
- **Print.** "Print Return" opens the whole return as a PDF in a new window, to print or save [V-2nd].
- **Friction worth noting:** a new account every year; a US mobile number is mandatory; negatives typed with a minus
  sign; no attachments; result of e-file takes 24-48 hours; fixed limits on copies of some forms [V].
- **Desktop stance (verbatim sense):** use a desktop or laptop with a current browser; **mobile devices are not
  recommended** [V]. The IRS itself treats a forms product as desktop-only.
- **Lesson.** This is what a "list of forms, no guidance" product feels like to an ordinary filer: usable only by people
  who already know the forms. TaxBeans today sits between this and an interview - it has plain-question input screens,
  but the user still chooses screens from a long list. [I]

### 2.9 1040.com and OLT (brief)

- **1040.com** https://www.1040.com/pricing/ (read in full): "Just one simple price. Every feature included for
  everyone." **$34.99 flat, federal and state**. "It doesn't matter who you are, how much you earn, or how you earn
  it." Free to prepare and to **preview the completed return; pay only when you file**. "No up-sells, just
  opportunities" - two optional add-ons priced on the pricing page (pay-with-refund $29.95, audit assistance $34.95).
  "One Price Guarantee". [V] This is the cleanest price presentation in the market. Weakness: slow site (score 50.9,
  7.8 s mobile load) [V].
- **OLT** [V-2nd]: among the cheapest, all situations included; "easy to use, but no tax form or data imports"; lets
  you review each sub-section before moving on; Trustpilot: "so confusing. Lack of clear instructions".

---

## 3. Comparison table

Cells without a label are [K] or [I]; see section 2 for the evidence behind each.

| | TurboTax Online | H&R Block Online | FreeTaxUSA | TaxAct | TaxSlayer | Cash App Taxes | Direct File (suspended) | Fillable Forms | **TaxBeans today** |
|---|---|---|---|---|---|---|---|---|---|
| Model | Interview | Interview + checklists | Interview, forms-flavoured | Interview | Interview | Light interview | Interview | Forms only [V] | Screen list by category |
| Jump around | Left menu, finished sections [V-2nd] | Yes | Top menu, any time | Left menu + bookmarks [V] | "Skip around pretty easily" [V-2nd] | Limited; "can catch you out" [V-2nd] | Checklist [V-2nd] | Form list [V] | Sidebar, any time |
| "What's left" | Section status in hub | Section status | Hub rows with amounts | Dashboard: completed / pending [V] | Section list | Section list | Checklist status markers [V-2nd] | None | None seen in brief |
| Questions per page | One [V-2nd] | Few | Several | Few | Several | Few | One [V-2nd] | n/a (form boxes) | Many (long screens) |
| Hides what doesn't apply | Tile picker + "show more" | Checklist gateways [Ours] | "Common" checklist per section | Picker | Picker | Picker | Eligibility checker, then gates [V] | Nothing hidden | Gated sections inside a screen; screen list not filtered |
| Document import | Photo, upload, employer / bank [V] | Photo via texted link; upload last year's 1040 [V-2nd] | Prior-year PDF; statement upload unclear [V-2nd] | Drag-drop W-2, 1099, last year's 1040; photo [V] | Some | W-2 photo only [V-2nd] | From IRS account (late) [V] | None | Azure extraction of 42 statement types + last year's 1040 |
| Review of what was read | Yes | "Confirm the data" [V-2nd] | Yes | Yes | - | "Check the transcribed fields" [V-2nd] | Yes | n/a | Yes (statement screen looks like the form) |
| Refund meter | Always, live | Always, on topic exit [Ours] | Always | Always | Always | Always | End of flow | None | Compute button |
| Final check | CompleteCheck [V] | Accuracy Review, 2 tiers [Ours] | Alerts list | Alerts | Check | Check | Section summaries + review [V-2nd] | "Limited error checking" [V] | Blocking flags at compute |
| See real forms before paying | **No - pay first** [V] | No | Yes | No | No | Yes (free) | Yes | Yes | Yes |
| Return PDF | One combined PDF; choice of "filed forms only" or "with worksheets" [V] | One PDF | One PDF | One PDF | One PDF | One PDF | One PDF | One PDF [V-2nd] | Print per form; zip wanted |
| Help | AI + context + paid human [V] | AI + chat on paid; human review extra [V-2nd] | Basic text; paid human [V-2nd] | AI that also finds screens [V]; paid human | Tier-based human [V-2nd] | Help centre only [V] | Info icon + live chat [V] | Line-by-line PDFs [V] | Help modal |
| Price (snapshot) | $0 (37%) / Deluxe $69-79 + $59 state [V-2nd] | $0 (52%) / $65 + $49 state [V-2nd] | $0 + $15.99 state [V-2nd] | $59.99 + $64.99 state [V-2nd] | $44.99 + $47.99 state [V-2nd] | $0 [V] | $0 | $0 | undecided |
| Price shown before start | No number on pricing page [V] | Yes | Yes | Yes | Yes | Yes | n/a | n/a | - |
| Upsell friction | Highest [V] | High; FTC order [V] | Low, once | Medium | Low-medium | None | None | None | None |
| Regulator action | FTC final order 2024 [V] | FTC $7M 2025 [V] | - | - | - | - | - | - | - |
| Desktop web | Full, equal to app | Full | Full, clearly desktop-first | Full | Full | Allowed, phone-first [V] | Responsive | **Desktop only recommended** [V] | Laptop only |
| Visual density | Very low | Medium | High | Medium | Medium | Low | Low | Form-dense | Form-dense |

---

## 4. What the comparison shows

### 4.1 Everybody converged on the same three-layer shape

A short picker ("what happened this year?") -> section hubs with status -> question screens. The differences are in
tone and in money, not in structure. Even the forms-flavoured cheap products (FreeTaxUSA, OLT) open each section with a
checklist. The only product with **no** relevance filter is Fillable Forms, and the IRS itself warns it is for people
who already know which forms they need. [V for the pieces, I for the synthesis]

### 4.2 The best-liked interface was the plainest one

Direct File: one question per screen, a checklist on the left, a summary after each section, no illustration, no
upsell, plain words - 94% positive, NPS +80 [V]. TurboTax gets "easiest to use" from reviewers and under 2 stars from
its own customers on Trustpilot [V-2nd]. Ease of the question screens is not what users remember; **how the money part
felt** is. [I]

### 4.3 Upsell and price friction, quantified as far as the evidence allows

No representative survey found. What can be stated:

| Measure | Figure | Label |
|---|---|---|
| Share of filers TurboTax's free tier actually covers | about 37% (Intuit's own disclosure) | [V-2nd] |
| Same for H&R Block | about 52% | [V-2nd] |
| FTC finding on TurboTax "free" ads | deceptive; final order Jan 2024, must show the share who qualify | [V] |
| FTC action on H&R Block | $7M; downgrade needed a support call and wiped entered data | [V] |
| Federal + one state, a homeowner who itemizes (snapshot) | TurboTax about $128-$143; TaxAct about $125; H&R Block about $114; TaxSlayer about $93; 1040.com $34.99; FreeTaxUSA $15.99; Cash App $0 | computed from [V-2nd] prices |
| Spread for the same return | roughly 8-9x between TurboTax and FreeTaxUSA | [I] from the row above |
| Extra fee to pay the bill out of the refund | $29.95-$54 depending on product | [V] CNBC, 1040.com |
| State return priced above the federal one | TaxAct: $64.99 state vs $59.99 federal Deluxe | [V-2nd] |
| Price printed on the pricing page before you start | TurboTax: none for DIY tiers | [V] |
| Add-on repetition (anecdotes) | "Max" re-offered after 5 declines; 4 audit-protection screens at final review | [V-2nd], single reviews |
| Cost of escaping an unwanted upgrade | "had to completely start over" (reviewer); H&R Block wiped data on downgrade (FTC) | [V-2nd], [V] |
| Site speed, paid vs free landing pages | free average 86.3 / 100, paid 54.7 | [V] VWO, speed only |

The pattern in user complaints is consistent across sources: (1) the price appears late, (2) one small item (a single
1099, a credit, an HSA) forces a tier upgrade, (3) add-ons are re-offered after "no", (4) leaving a tier is hard,
(5) you cannot see your own forms until you pay. [V-2nd, I for the grouping]

### 4.4 Desktop web is nobody's stated priority - and that is an opening

TurboTax, H&R Block and TaxAct market phone photo capture and apps; Cash App names the phone first [V]. But the two
products built around real forms (Fillable Forms; FreeTaxUSA in practice) are desktop-first, and the IRS says outright
"mobile devices are not recommended" for a forms product [V]. No recent figure for phone vs computer filing was found;
the one number located (42% "have used a mobile device to file") is undated and of unknown quality [V-2nd]. A laptop-only
stance is defensible for a form-accurate product as long as it is **said up front** and the phone has one job:
photographing documents. [I]

---

## 5. Patterns to adopt / adapt / avoid

### Adopt (use as they are)

| # | Pattern | Why | Who does it best |
|---|---|---|---|
| A1 | **One flat price, printed on the first page, with the sentence that it is the same for everyone** | Removes the top complaint in the category at zero design cost; makes the tier decision disappear | 1040.com ("Just one simple price. Every feature included for everyone.") [V]; FreeTaxUSA |
| A2 | **Prepare free, see the finished return free, pay only to file / download the final copy** | "Can't see my forms until I pay" is a named grievance; seeing the real 1040 is our strongest proof of accuracy | 1040.com [V], FreeTaxUSA [K] |
| A3 | **Left-hand checklist with a status mark per item, grouped in 4-5 plain-word groups** | Answers "where am I, what's left" without a progress bar; still lets the user jump | Direct File ("You and your family / Income / Deductions and credits / Your taxes") [V-2nd] |
| A4 | **A summary at the end of each group, each line editable, returning to the summary after the edit** | Catches mistakes early and is the natural place to show amounts | Direct File [V-2nd], TurboTax hubs [Ours] |
| A5 | **One combined PDF of the return as the main download**, with a choice of "what the IRS gets" vs "everything including worksheets" | Every competitor does this; it is what a lender, a preparer or next year's software asks for | TurboTax Print Center [V] |
| A6 | **Review-what-was-read step after every upload**, on a screen that looks like the document | Users distrust silent imports; all products that read documents do this | H&R Block ("confirm the data") [V-2nd]; ours already does |
| A7 | **Offer last year's return as the very first thing, skippable** | Saves the most typing for the least effort; industry standard | TaxAct (drag-drop a 1040) [V], H&R Block [V-2nd] |
| A8 | **Refuse out-of-scope situations at the door, not at the end** | Cash App's complaints are all "found out late" | Direct File's eligibility checker [V] |
| A9 | **Add-ons, if any ever exist, are listed with prices on the pricing page and offered once** | The honest form of the same thing others nag about | 1040.com [V] |

### Adapt (the idea is right, the execution needs changing for us)

| # | Pattern | Change needed | Who does it best |
|---|---|---|---|
| B1 | **"About your year" picker** that tailors the screen list | Competitors use it to pick a price tier; we use it only to shorten the list. Must be re-openable at any time, and an uploaded document must tick the matching item by itself | TurboTax tiles [K]; H&R Block checklist gateways [Ours] |
| B2 | **Section hub rows with Start / Edit, amount, "needs attention"** | Our sidebar becomes this: only picked items, each with a status and the amount it produced | TurboTax [Ours], TaxAct dashboard [V] |
| B3 | **One question per screen** | Right for gates and consequential choices; wrong for our statement screens and for detail entry on a laptop, where a short group of related fields is faster. Use "one decision per screen, one group of fields per screen" | Direct File [V-2nd] for gates; FreeTaxUSA [K] for grouped fields |
| B4 | **Always-visible refund / amount due** | Update after save or compute, never per keystroke; show what the last change did | H&R Block [Ours] |
| B5 | **Search that finds the right screen** ("where do I enter my student loan interest?") | TaxAct uses AI for this; a plain search over screen titles and plain-word synonyms gives most of the value with no risk of wrong tax advice | TaxAct Intelligence [V]; H&R Block "Take Me To" [Ours] |
| B6 | **Forms view next to the interview** | Online competitors mostly dropped it; for us it is the differentiator: every number on the return links back to the screen that produced it, and every screen can show "this goes to Form 1040 line X" | Desktop TurboTax / H&R Block [Ours]; nobody online |
| B7 | **Phone only as a camera** | A texted link to photograph a document, nothing else, keeps the laptop-only promise | H&R Block ("no app required") [V-2nd] |
| B8 | **Tier by help level, not by forms** | Only if paid human help is ever sold | TaxSlayer [V-2nd] |

### Avoid

| # | Anti-pattern | Why | Worst offender |
|---|---|---|---|
| C1 | Price that depends on which forms the return turns out to need | The user cannot predict it; it produces the "forced upgrade" complaint and two FTC actions | TurboTax, H&R Block [V] |
| C2 | No price on the pricing page; "start for free" on every tier | Reads as a trap to anyone who has been caught before | TurboTax [V] |
| C3 | Re-offering an add-on after "no"; add-on screens inside the final review | Counted in reviews; destroys the goodwill the interview built | TurboTax [V-2nd] |
| C4 | Downgrade or change of mind that loses entered data | FTC-sanctioned | H&R Block [V] |
| C5 | Forms hidden until payment | Blocks self-checking; our users can't judge accuracy without it | TurboTax [V] |
| C6 | Fees for paying from the refund, refund loans, "pay later" credit | Financial-product upsell on a tax form; not our business | TurboTax, TaxAct, TaxSlayer [V] |
| C7 | A full list of every form with no filter | Usable only by people who know the forms - the IRS says so itself | Fillable Forms [V] |
| C8 | Mandatory phone app / phone number to use a computer product | Friction with no user benefit | Cash App Taxes, Fillable Forms [V] |
| C9 | "Free" or "max refund" claims, star ratings and badge walls on the first page | The claims regulators went after; a small honest product gains nothing by copying them | TurboTax [V] |
| C10 | Help text "very basic, almost crude" | The stated weakness of the product otherwise closest to our positioning | FreeTaxUSA [V-2nd] |
| C11 | Per-keystroke refund meter, celebration screens, mixed-unit "you saved $X" totals | Already rejected in our desktop studies | TurboTax desktop [Ours] |
| C12 | New account every year; 24-48 h wait to learn of an error | Avoidable friction | Fillable Forms [V] |

---

## 6. Positioning options for TaxBeans

The owner cannot yet name the main customer. Each option below says who it suits and what it costs. All [I].

| Option | One-line promise | Suits | Risk |
|---|---|---|---|
| **P1 "Honest forms" (recommended)** - hybrid | "Tell us about your year. We show only the screens you need, in plain words, and every number on your return links to where it came from. One price." | Ordinary filers who distrust TurboTax pricing; ex-Direct File users; FreeTaxUSA users who want better help and document reading | Needs the picker, status sidebar and plain-language pass before it is true |
| P2 Full interview | TurboTax-style, one question per screen everywhere | Most anxious first-time filers | Largest build; competes head-on with the best-funded product on its strongest ground; throws away the form-accuracy edge |
| P3 Better Fillable Forms | "The real forms, with the maths done and your documents read for you" | Confident filers, ex-preparers, people who used to file on paper | Contradicts the owner's own description of the customer ("not tax people") |
| P4 Free / near-free | Match FreeTaxUSA / Cash App on price | Price-driven switchers | A price war with two established free products; no room to fund help |

**Why P1.** It is the only option consistent with all of the owner's requirements at once (non-expert users, save time,
never confuse, form-accurate, laptop). It uses what we already have that competitors do not: reading 42 kinds of
statement and last year's 1040, real IRS-looking forms visible at any time, and broad form coverage (K-1, multi-form
cases that Cash App refuses). And it leaves the customer question open: the same picker serves a W-2-only filer (five
screens) and a landlord with a K-1 (thirty), without a tier between them.

**Price stance under P1.** One number on the first page, same for everyone, federal and state stated separately only if
state exists. Prepare and view the whole return free; pay to download the final copy / file. No add-ons at launch. The
market's own flat offers show where a flat price can sit and still look honest: 1040.com $34.99 all-in; TaxAct's
new-customer flats $55-$70; FreeTaxUSA $15.99 with a state [V, V-2nd]. Choosing the number is an owner decision; the
presentation rule (A1, A2, A9) is the finding.

**Three sentences that could go on the first page** (to test, not to ship): "One price for everyone - it never changes
because of what's on your return." "See your finished tax forms before you pay." "Every number shows where it came from."

---

## 7. Concrete implications

### 7.1 Navigation model

1. Keep free movement (every reviewer praises "skip around"; nobody praises being locked in a sequence) [V-2nd].
2. Add a recommended order on top of it: a **Continue** button that always goes to the next unfinished item, so a user
   who never touches the sidebar still finishes. Direct File and TurboTax both work this way. [V-2nd, K]
3. Sidebar becomes the Direct File checklist: 4-5 plain groups, only the items that apply, a status mark each
   (not started / in progress / done / needs attention) and, where it helps, the amount. [A3, B2]
4. Suggested group names in filer language rather than ours - a point to settle with the language reviewer:
   "Your documents" (today: Statements), "About you and your family" (Personal - and it should come **first**, as in
   every competitor, because filing status and dependents decide what else applies), "Money you received" (Incomes),
   "Things that lower your tax" (Deductions), "Your tax return" (Tax Return). Every product studied starts with the
   person, not with documents; TaxAct and H&R Block then offer the upload. [V-2nd, K, I]
5. End every group on a summary page (A4), and the whole flow on: check (two tiers) -> result explained -> forms -> download.
6. A search box over screens with everyday synonyms ("daycare" -> child care credit) (B5).

### 7.2 Relevance filtering of screens

1. One picker at the start, "About your year", 12-20 tick boxes in plain words grouped under 4 headings, with a
   "not sure" explanation on each. Competitor wording to imitate: first-person, concrete ("I had a job", "I sold
   shares", "I paid for child care"), never form numbers. [Ours: H&R Block checklists; K: TurboTax tiles]
2. The picker **only shortens the list**; it must never set a price (the single thing that makes competitor pickers
   feel like a trap). [C1]
3. Three ways an item gets onto the list: ticked in the picker; a document of that kind was uploaded; an answer on
   another screen implies it. Uploads should tick the picker for the user.
4. A visible, always-available "Add something else" that opens the full catalogue with search - the escape hatch that
   Cash App lacks and Fillable Forms has too much of.
5. Screens not picked are hidden, not greyed. Unticking an item that has data asks first and keeps the data (H&R
   Block was fined for the opposite). [V]
6. Inside a screen, the same rule the brief already states: a gate question first, sections appear only after "yes".
7. Say what is out of scope before the user types anything (A8).

### 7.3 Return-forms list and download

1. **Show only forms this return files.** No competitor shows an unfiled form in the return; Fillable Forms shows only
   forms the user added. [V, K]
2. **Order on screen:** Form 1040 first, then schedules, then other forms (the owner's rule). This is close to, but not
   the same as, the IRS order. The IRS / preparer convention is Form 1040, then everything by the "Attachment Sequence
   No." printed top-right of each form, with supporting statements last [V-2nd, Intuit community answer and IRS VITA
   printing guide]. Under that rule some "other forms" fall between schedules (for example Form 8949 sits next to
   Schedule D). Recommendation [I]: use the owner's grouping for the on-screen list (easier to scan for a lay user),
   and attachment-sequence order **within** each group and for the page order of the combined PDF, so the PDF matches
   what a preparer, a lender or the IRS expects. Worth confirming the sequence numbers against the forms in
   `docs/IRS-Forms/2026`.
3. **Combined PDF first, zip second.** Every product studied gives one PDF of the whole return [V for TurboTax and
   Fillable Forms, K for the rest]. Nobody offers a zip [K]. A zip of 12 files is harder for an ordinary user (unzip,
   which file is "my return"?) and is the wrong shape for the usual reasons people need a copy: mortgage, student aid,
   next year's software, their own records. Recommended actions, in this order: "Download my tax return (one PDF)";
   "Print"; then, under "More", "Download each form separately (zip)" - which satisfies the owner's request without
   making it the main path. File name should say what it is and the year, never an internal id.
4. Offer TurboTax's two scopes: "What gets filed" and "Everything, including worksheets for my records" [V].
5. Put a one-line plain description beside every form name ("Schedule B - interest and dividends over $1,500"), since
   the user "will not remember form numbers".
6. Keep "see the forms before paying" (A2). "Show all fields" stays a debug-only switch (brief).
7. From each form, a line should link back to the screen that produced it (B6) - the feature no online competitor has.

### 7.4 Language level

1. Benchmark is Direct File and TurboTax: a question a person can answer without knowing a form exists; the form name
   comes second, in smaller type, for people who are holding the paper. FreeTaxUSA's box-label style is the benchmark
   for statement screens only. [V-2nd, K]
2. Full-sentence answers for choices that change the return; plain Yes / No for gates. [Ours]
3. Each help panel in the same three parts: what this is; what counts / what doesn't; where to find it on your
   document. FreeTaxUSA's thin help is its main stated weakness - this is where a small product can be visibly
   better. [V-2nd, Ours]
4. Warnings say what to do, not which rule fired. Section and sidebar names are filer words (7.1 item 4).
5. AI help: three competitors now ship it (TurboTax Intelligence, H&R Block AI Tax Assist, TaxAct Intelligence) [V].
   It is not needed to compete at launch; a good search and good static help cover the "find the screen / what does
   this mean" cases. Record as a later decision, not a gap. [I]

### 7.5 Laptop-only stance

1. Say it on the first page, as a benefit and with the reason: forms are shown full-size, exactly as the IRS prints
   them. The IRS takes the same line for its forms product [V].
2. On a phone, show a short page - what TaxBeans is, "open this on a computer", a way to email oneself the link - not a
   broken layout.
3. Consider the phone-as-camera link (B7) later; competitors have trained users to expect to photograph a W-2 [V].
4. Use the laptop: a persistent sidebar checklist and a side help panel fit at 1366 px wide, where phone-first
   competitors waste the width on one centred column [K, Ours]. Speed is a cheap trust signal - the two fastest landing
   pages tested belong to the same honest-price company [V].

---

## 8. Top 10 takeaways

1. Price presentation, not interview quality, decides how users feel about a tax product; the two market leaders are
   both under FTC orders for it.
2. The simplest honest position is open: one price, on the first page, same for everyone, see your forms before paying.
3. Every successful product filters by a short "about your year" picker; the only one that doesn't is the IRS forms
   product that warns ordinary filers away.
4. The best-liked interface ever measured (Direct File, 94% positive) was a left checklist + one decision per screen +
   a summary per section, in plain words, with nothing sold. It is suspended and its users are looking.
5. Keep free jumping, add a Continue path and per-item status - "where am I / what's left" is missing today.
6. Person first, documents second: every competitor opens with who you are, then offers the upload.
7. One combined PDF is the universal download; zip is a secondary convenience.
8. On-screen: 1040, schedules, other forms. In the PDF: IRS attachment sequence order.
9. Real forms, visible at any time and linked to their source, is the one thing no online competitor offers - it is
   the differentiator, provided the screens in front of it use filer language.
10. Laptop-only is defensible for a forms-accurate product if stated up front; the phone's only job is the camera.

## 9. What I did NOT cover

- Hands-on use of any online competitor (no accounts). All screen-level detail marked [K] needs a look at the real product.
- Reddit, app-store reviews, Wirecutter's 2026 pick, PCMag's full reviews, NerdWallet's review bodies (all blocked or
  not returned); the IRS Fillable Forms user guide PDF (too large to read) and Direct File screenshots (blocked).
- State returns, e-file and payment flows, refund tracking, amended returns, prior-year filing.
- Paid human-help products (TurboTax Live, H&R Block pro tiers) beyond their price and where they are pushed.
- Accessibility testing of any product - only published statements and one legal history.
- Spanish-language support (Direct File, TurboTax and H&R Block have it).
- Whether Direct File returns for the 2027 season: no announcement found; not confirmed either way in December 2026.
- Tax-year-2026 prices for anyone except what TurboTax's page shows (which is no price).
