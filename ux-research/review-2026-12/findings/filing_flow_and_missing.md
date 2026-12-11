# Filing flow and what is missing for a complete, sellable self-filing product

Reviewer area: what TaxBeans lacks to be a complete US self-filing product. Written 2026-12-10. Analysis only; nothing in
the app was changed, and the live app was not opened (all app facts below are **from code, not seen live**).

## How to read this file

- **[V]** = verified this session on an IRS page or IRS PDF (URL given). **[S]** = seen only in a search snippet.
  **[NV]** = could not verify. **[I]** = my inference or general market knowledge, not an IRS statement.
- IRS editions read: Pub 1345 Rev. 10-2026; Pub 3112 Rev. 11-2026; Pub 1436 Rev. 10-2026 (TY2026); Pub 4164 Rev. 12-2025
  (processing year 2026 - the newest posted, so its calendar dates are last season's); Form 8453 (2026); Pub 4557 Rev. 6-2024;
  Pub 1167 (Rev. Proc. 2026-31); 2025 Instructions for Form 1040 (the 2026 instructions are not posted yet).
- Sizes: **S** = days, **M** = 1-3 weeks, **L** = a month or more (one developer). "Blocks" = blocks which launch.
- Scope rule kept: electronic **self**-filing only. Nothing here is for paid preparers.

## Main sources (all irs.gov unless noted)

| Topic | URL |
|---|---|
| Pub 1345, handbook for e-file providers | https://www.irs.gov/pub/irs-pdf/p1345.pdf |
| Pub 3112, e-file application and participation | https://www.irs.gov/pub/irs-pdf/p3112.pdf |
| Pub 1436, ATS test package TY2026 | https://www.irs.gov/pub/irs-pdf/p1436.pdf |
| Pub 4164, MeF guide for developers | https://www.irs.gov/pub/irs-pdf/p4164.pdf |
| MeF operational status (open / shutdown dates) | https://www.irs.gov/e-file-providers/modernized-e-file-operational-status |
| Form 8453 (2026) | https://www.irs.gov/pub/irs-pdf/f8453.pdf |
| Self-Select PIN, prior-year AGI | https://www.irs.gov/individuals/electronic-filing-pin-request and https://www.irs.gov/taxtopics/tc255 |
| IP PIN | https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin and the IP PIN FAQ page |
| Paper refund cheques ending (FS-2026-02), CP53E | https://www.irs.gov/pub/taxpros/fs-2026-02.pdf , https://www.irs.gov/individuals/understanding-your-cp53e-notice |
| Direct debit (EFW) | https://www.irs.gov/payments/pay-taxes-by-electronic-funds-withdrawal |
| Payments, cards, plans | https://www.irs.gov/payments , https://www.irs.gov/payments/payment-plans-installment-agreements |
| Extensions | https://www.irs.gov/forms-pubs/extension-of-time-to-file-your-tax-return , https://www.irs.gov/taxtopics/tc304 |
| Amended returns FAQ | https://www.irs.gov/filing/amended-return-frequently-asked-questions |
| Where to mail a paper return | https://www.irs.gov/filing/where-to-file-paper-tax-returns-with-or-without-a-payment |
| Pub 1167, substitute (software-printed) forms | https://www.irs.gov/pub/irs-pdf/p1167.pdf |
| Where's My Refund | https://www.irs.gov/wheres-my-refund |
| Reject code explanations (IRS plain text) | https://www.irs.gov/filing/free-file-fillable-forms/ind-181-01 (pattern: `/<code>`) |
| Identity verification letters | https://www.irs.gov/identity-theft-fraud-scams/identity-and-tax-return-verification-service |
| 26 CFR 301.7216-1/-2/-3 (non-IRS host) | https://www.law.cornell.edu/cfr/text/26/301.7216-1 (and -2, -3); Rev. Proc. 2013-14: https://www.irs.gov/irb/2013-03_IRB |
| FTC Safeguards Rule 16 CFR 314.4 (non-IRS) | https://www.law.cornell.edu/cfr/text/16/314.4 |
| New York driver's licence rule (state) | https://www.tax.ny.gov/pit/efile/individual-driver-license.htm |

---

## Where the product stands today (from code)

What exists:
- Sign up, sign in with password plus a text-message code (`auth/`, `mfaEnrolledGuard` in `auth/auth.guards.ts`), "Forgot password?".
- "Get started" steps: Last year 1040 -> Select tax scenarios -> Select statements -> Your checklist
  (`components/get-started-steps.component.ts`).
- "Your checklist" with "Messages from your return" and a **Fix** / **Review** button per message
  (`forms/form-your-checklist.component.ts:167-185`).
- "Compute return" button in the top bar; blocking messages can be overridden with "Compute anyway" unless the message is on
  the non-overrideable list (`service/tax-return.service.ts:82-86, 315`).
- About 120 return-form previews, each with Print (`utils/print-tax-form.ts`); PDF export library `pdf-lib`.
- Refund screen: direct deposit, Form 8888 split, apply to next year (`forms/form-refund-and-amount-owed.component.ts`).
- Identification: SSN/ITIN, IP PIN (taxpayer and spouse), date of birth, occupation. Third party designee screen.
- "Extension of time" screen and a Form 4868 preview. The screen says: "This app doesn't send anything to the IRS:".
- Profile menu: Account (name, phone), Payment, Support, Sign out. Year selector. Bell with a messages dialog.
- Backend: audit log, support requests and a support dashboard, access codes, `DELETE /api/user-data/reset` and
  `GET /api/user-data/snapshot` (no user-facing screen calls these - grep of `src/app`).

What does not exist anywhere in the code (grep of UI and backend):
- any "file my return" step, e-file or paper;
- a return summary screen (refund / amount owed in plain words);
- signing data (Self-Select PIN, prior-year AGI as a signing item, signature date, perjury consent);
- direct debit of a balance due; Form 1040-V; mailing address; assembly instructions;
- a frozen copy of the filed return; submission status; reject handling;
- state returns of any kind;
- real payment (the card tab is a demo), prices, receipts;
- Terms, Privacy policy, 7216 consent texts (the links are dead - see L-1);
- analytics, translations, a help centre, search.

---

# A. The e-file journey as the user lives it

Design principle used throughout: **one linear "File" path with numbered steps**, shown only when the inputs are done. Every
step says what will happen next and can be left and resumed. No form numbers in headings; the form number goes in small grey
text for those who want it.

```
 File your 2026 return
 (1) Check   (2) Summary   (3) Your forms   (4) Refund / payment   (5) Prove it's you   (6) Sign   (7) Pay TaxBeans   (8) Send
     done        done          done              you are here
```

A precondition for the whole section: the IRS rules below are for an **Online Provider**. A do-it-yourself site that sends
returns itself needs three IRS roles: Software Developer + Transmitter + Online Provider [V Pub 1345 glossary, Pub 3112]. With a
partner that transmits for us, we would be Software Developer + Online Provider (possibly also "Intermediate Service
Provider") [I - my reading of the definitions]. Either way the user-facing duties in Pub 1345 still land on our screens.

## A0. Before the user ever starts: "Can I e-file with TaxBeans?"

- **What the user needs**: to learn in the first ten minutes - not after four hours - whether their return can be sent online.
- **Rules**: fiscal-year and dual-status returns cannot be e-filed at all [V Pub 4164 s.1.7.2]. A return that must mail a paper
  not on Form 8453's list cannot be e-filed [V Form 8453 (2026): "you can't file the tax return electronically"]. A filer
  applying for an ITIN (Form W-7) must mail the return [V irs.gov/tin/itin/how-to-apply-for-an-itin]. Only TY2026, 2025 and
  2024 are accepted in the 2027 season [V Pub 1436].
- **Missing today**: there is no eligibility check. The scenario picker and the identification screen already hold most signals
  (ITIN, date of death, fiscal year on the extension screen).
- **Screen**: a one-line status chip that lives in the header of the File path and on the checklist:
  "You can file online" / "You will need to print and mail - here is why".
- **Language risk**: "e-file", "MeF", "transmit". Say "send your return to the IRS online".
- **Design now**: yes, fully. The list of our own not-yet-e-fileable forms (48 preview-only forms, `efile_mapping_plan.md` gap 2)
  feeds the same chip.

## A1. Finish inputs -> final check

- **What the user sees**: one list, two tiers. "Must fix before you can file" (red) and "Please look at these" (amber). Each
  row: plain sentence, where it is, a **Fix** button that opens the screen at the field, and for amber rows "This is right"
  (an override the user owns).

```
 Step 1 of 8  -  Check your return
 ---------------------------------------------------------------------------------
 2 things to fix                                                        3 to look at
 ---------------------------------------------------------------------------------
 [!] Your spouse's date of birth is missing.            Personal > Spouse   [ Fix ]
 [!] A W-2 from Acme Corp has no Social Security wages.  Statements > W-2    [ Fix ]
 ---------------------------------------------------------------------------------
 [?] Your tips ($4,200) are more than your tip limit...  Incomes > Tips      [ Look ]  [ This is right ]
 ---------------------------------------------------------------------------------
 Things you told us are right (1)                                         [ Show ]
   - "Mortgage interest is higher than the lender statement"  - you confirmed 3 Feb, 4:12 pm   [ Undo ]
```

- **Missing today**:
  - The checklist has the messages and Fix/Review, but there is no gate that says "you are ready to file".
  - Compute messages are **not saved** (`tax_return_flag` is never written; `efile_mapping_plan.md` gap 4), and the
    blocked/OK status is kept per account, not per return or year. A filing step cannot trust it.
  - Overrides are a single "Compute anyway" for all messages at once. For filing, each override must be listed, dated and
    kept with the filed copy - the user is signing under penalty of perjury over those choices.
  - A second class of checks does not exist at all: **IRS acceptance checks** (name and SSN shape, the IRS "name control",
    whole-dollar amounts, form count limits such as 8 Schedule C, 50 W-2 [V accepted-forms list], EIN formats). These are not
    tax errors; they are "the IRS computer will bounce this" errors, and they belong in this same list.
- **Language risk**: today's messages come from the compute engine and cite lines and form numbers. Each needs a
  plain-language first sentence. "Override" is our word; users understand "This is right".
- **Design now**: all of it except the exact IRS business rules (those arrive with the schema package).

## A2. Plain summary of the return

- **What the user sees**: the answer to "what did I just do?" in five numbers, then the "why".

```
 Step 2 of 8  -  Your 2026 return in plain words
 ------------------------------------------------------------------
   Your refund                                   $1,284
 ------------------------------------------------------------------
   Money you earned and received                $68,400    [ what's in this ]
   Minus amounts that are not taxed            - $17,300   [ what's in this ]
   Income that is taxed                         $51,100
   Tax on that income                            $6,020
   Minus credits                                - $2,200    Child tax credit
   Already paid (taken from your pay)           - $5,104
 ------------------------------------------------------------------
   Filing as: Married, one return together      Compared with last year: refund up $310
   You are taking the standard deduction ($32,200) because it beats your itemized total ($21,950).
   [ See joint vs separate comparison ]
```

- **Missing today**: no such screen. The user must open the Form 1040 preview and read lines 11b, 15, 24, 33, 35a, 37.
  The joint-vs-separate and EIC comparison panels exist (`components/optimizer-comparison-panel.component.ts`,
  `eic-comparison-panel.component.ts`) but are not gathered in one place.
- **Data to collect**: none. Last-year comparison can use the uploaded prior-year Form 1040.
- **Language risk**: "AGI", "taxable income", "withholding". Use the phrases above and give the form line in grey.
- **Design now**: yes, fully.

## A3. View and download the forms

- **What the user sees**: only the forms in this return, Form 1040 first, then schedules, then other forms; "Download all
  (PDF)" and "Download all (zip)"; a note "This is a copy for your records. It is not filed yet."
- **Missing today**: the sidebar lists every possible form (owner knows); no combined PDF, no zip (no zip library in
  `package.json`); "Show all fields" is a debug aid. A pre-filing copy should carry a visible "NOT FILED - REVIEW COPY" mark so
  nobody mails it by accident; the mailing copy and the filed copy must not.
- **Rule that bites here**: Pub 1345 requires that what is transmitted is "identical to the information provided to the
  taxpayer on the copy of the return" [V]. So the PDF the user downloads after sending must be made from the frozen
  filed data, not from a later recompute.
- **Design now**: yes.

## A4. Refund or payment choice

### If a refund

- **Rules**:
  - Routing number 9 digits, first two 01-12 or 21-32; account up to 17 characters; checking or savings; US accounts in the
    filer's name [V 2025 Instructions for Form 1040, lines 35b-35d].
  - **Paper refund cheques have largely ended.** The IRS "generally stopped issuing paper refund checks for individual
    taxpayers after Sept. 30, 2025" [V FS-2026-02]. A return with no bank details is still accepted, but the IRS then mails
    notice CP53E, the filer has 30 days to answer in IRS Online Account, and with no answer a cheque goes out after about six
    weeks [V FS-2026-02; CP53E page].
  - Split over up to three accounts with Form 8888; the savings-bond option ended 1 Jan 2025 [V].
  - The provider must not change bank details after the user signs, must tell the user they cannot be changed after
    acceptance, and "must never charge a separate fee for Direct Deposit" [V Pub 1345].
  - Refund timing to quote: status visible 24 hours after an accepted e-file; about 3 weeks e-filed, 6 weeks or more mailed;
    a refund that includes the earned income credit or additional child tax credit cannot be paid before mid-February
    [V Where's My Refund; 2025 instructions].
- **Missing today**: the screen collects the data, but (a) the "no bank account" path must now explain CP53E and the delay
  instead of offering "mail me a cheque" as a normal choice; (b) no re-type-to-confirm of the account number; (c) no bank
  name look-up from the routing number as a sanity check [I - common competitor pattern]; (d) bank numbers are stored as
  plain text (`efile_mapping_plan.md` owner question 6); (e) no pointer for people without a bank account (prepaid cards and
  wallets with a routing and account number work [V IR-2026-140]).

### If money is owed

```
 Step 4 of 8  -  You owe $812.  How do you want to pay the IRS?
 ( ) Take it from my bank account             <- sent with the return; no fee
       Routing number [_________]  Account number [_________________]  ( ) Checking ( ) Savings
       Take the money on  [ 04/15/2027 ]      any day up to April 15, 2027
       Daytime phone      [ (___) ___-____ ]
 ( ) I'll pay on the IRS website myself (IRS Direct Pay, free)          [ how ]
 ( ) I'll pay by card (the card company charges about 1.75% - 1.85%)    [ how ]
 ( ) I'll mail a cheque                                                 prints a payment slip (Form 1040-V)
 ( ) I can't pay it all now                                             payment plan options
 -------------------------------------------------------------------------------------------------
 Whatever you choose, the $812 is due April 15, 2027. Filing on time without paying still avoids the
 larger late-filing penalty.
```

- **Rules**:
  - Direct debit ("electronic funds withdrawal") exists only inside an e-filed return; no IRS fee; date may be any day up to
    the due date; after the due date the date must be the day of sending (or within the five days before it); it cannot be
    changed after acceptance; cancel by phone 888-353-4537 no later than 11:59 pm ET two business days before
    [V EFW page]. Fields: routing, account, type, amount, date, daytime phone [V EFW record instructions].
  - The debit consent text is fixed: "Only the approved EFW text displayed in this publication is to be used" [V Pub 4164
    s.8.13].
  - Up to four next-year estimated payments (Form 1040-ES) can be scheduled in the same e-filed return [V EFW page].
  - Card fees: debit about $2.10-$2.15; credit 1.75%-1.85%, minimum $2.50 [V, page reviewed 22-Oct-2026 - re-check yearly].
  - Payment plans: short-term up to 180 days, no set-up fee; long-term online if $50,000 or less; set-up $29 with direct debit,
    $69 otherwise (online) [V]. Form 9465 can be e-filed with the return (max 1) [V accepted-forms list].
  - Do **not** offer EFTPS: it is being closed to individuals [V FS-2026-02].
- **Missing today**: everything in this box. The app computes the amount owed and the penalty but offers no way to pay and
  no explanation of how. No Form 1040-V.
- **Language risk**: "electronic funds withdrawal", "EFW", "settlement date", "installment agreement". Use "take it from my
  bank account", "the day the money leaves", "payment plan".
- **Design now**: the whole screen and its wording; the storage design (encrypted, masked after filing). **Must wait**: the
  exact XML element for the payment record (plan phase 1).

## A5. Prove it is you (identity for signing)

- **Rules** [V Topic 255; electronic-filing-pin-request page; Pub 4164 s.8.9; Pub 1436]:
  - A self-filer signs with a **Self-Select PIN**: "any five numbers except all zeros", chosen by the user.
  - To prove identity each signer gives date of birth **and** either last year's **original** adjusted gross income or last
    year's Self-Select PIN. If both are sent only one must match.
  - Joint return: "each spouse needs to enter their own" PIN and their own proof.
  - First-time filer over 16: enter zero. Last year's return not yet processed: enter zero. Amended last year: use the
    original figure. A primary taxpayer under 16 who has never filed cannot use this method.
  - An **IP PIN** (6 digits, new every calendar year) "will serve to verify your identity instead of" the AGI or old PIN.
    Anyone on the return who has one must give it - taxpayer, spouse and **dependents** - or the return is rejected.
    Dependents' IP PINs are needed on e-file only, not on paper.
  - Form 8879 / 8878 and the "Practitioner PIN" are **not for self-filers**: "If a taxpayer is filing through an On-Line
    Provider, this option is not available" [V Pub 1436]. Confirmed: do not build them.
  - Driver's licence: the IRS does not ask for it. Some **states** do (New York requires the ID details or a "no ID" mark
    [V tax.ny.gov]; Alabama, Ohio [S]). Only relevant once state returns exist.

```
 Step 5 of 8  -  Prove it's you
 The IRS checks one number from last year to make sure this return really comes from you.

 Maria                                                    Date of birth: 03/14/1984  (from your details) [change]
   Last year's adjusted gross income   [ $ 61,250 ]       We found this on the 2025 return you uploaded (line 11).
        ( ) I didn't file a 2025 return        ( ) My 2025 return was filed late / not processed yet
        ( ) I'd rather use last year's 5-digit signing PIN  [_____]
   Do you have a 6-digit IRS identity PIN (IP PIN) for 2027?   (o) No  ( ) Yes [______]   [ what is this? ]

 Ali (spouse)   ... the same block ...
 Children: does Sam have an IP PIN letter from the IRS?   (o) No  ( ) Yes [______]
```

- **Missing today**: Self-Select PIN; prior-year AGI as a per-signer signing item; prior-year PIN; dependent IP PINs
  (`Dependent` has no column). The prior-year upload already tells users to "Keep your 2025 adjusted gross income handy"
  (`forms/form-prior-year-1040.component.ts:203`) and could prefill it.
- **This is the biggest reject source in the market** [I]: prior-year AGI mismatches (IRS codes IND-031-04 / IND-032-04 [V]).
  The three radio choices above exist to steer people to "0" in the cases where 0 is the right answer.
- **Language risk**: very high. "AGI", "Self-Select PIN", "IP PIN" and our own sign-in code are four different numbers.
  Name each by what it does: "last year's income figure (line 11 of last year's Form 1040)", "your signing PIN - pick any 5
  digits", "IRS identity PIN - only if the IRS mailed you one".
- **Timing trap**: the IRS "Get an IP PIN" tool is offline from 16 Nov 2026 until mid-January 2027 [V]. Help text must say so.
- **Design now**: fully. **Wait**: nothing but element names.

## A6. Consents and signing

- **Rules**:
  - The perjury statement must be shown **before** the PIN boxes [V Pub 4164 s.8.12]. Text: "Under penalties of perjury, I
    declare that I have examined this return and accompanying schedules and statements, and to the best of my knowledge and
    belief, they are true, correct, and complete." [V]
  - Consent to disclosure, also fixed text: "I consent to allow my Intermediate Service Provider, Transmitter, or Electronic
    Return Originator (ERO) to send my return to IRS and to receive the following information from IRS..." (acknowledgment or
    reject reason, reason for any delay, refund date) [V].
  - The debit authorisation text appears only when direct debit was chosen [V].
  - Software must carry "proper language and version indicators for Consent to Disclose and Jurat statements" [V Pub 1345].
  - The provider must capture IP address, date, time, time zone and a device ID for each submission [V Pub 1345].
  - Before sending, an account holder must pass a second factor [V Pub 1345: "validate access to a second factor ... before
    being permitted to electronically transmit"]. We already have text-message codes at sign-in; a fresh code at this step is
    the safe reading.
  - **Separate from the IRS texts**: any use of return data beyond preparing the return (marketing other products, sharing
    with a third party not covered by the rules, sending data outside the US) needs a 7216 consent on its own screen, opt-in
    only, never a condition of service, never asked after the return is presented for signature [V 301.7216-3; Rev. Proc.
    2013-14]. So if we ever want one, it must come **before** this step, not on it.

```
 Step 6 of 8  -  Sign your return
 Read this. It is the same promise you would sign on paper.
 +--------------------------------------------------------------------------------------------+
 | Under penalties of perjury, I declare that I have examined this return and accompanying   |
 | schedules and statements, and to the best of my knowledge and belief, they are true,      |
 | correct, and complete.                                                                    |
 | I consent to allow my ... Transmitter ... to send my return to IRS and to receive ...     |
 | [only if bank debit]  I authorize the U.S. Treasury ... to initiate an ACH ... withdrawal |
 +--------------------------------------------------------------------------------------------+
 In plain words: you are telling the IRS everything here is true as far as you know, and you let
 TaxBeans send it and hear back whether it was accepted.

 Maria:  pick a 5-digit signing PIN [_____]   [x] I have read this and I sign          today, 12 Feb 2027
 Ali:    pick a 5-digit signing PIN [_____]   [x] I have read this and I sign
         Ali must do this himself. [ Ali is here with me ]  [ Send Ali a link to sign ]
```

- **Missing today**: all of it (no jurat, no signature date - `out_form_1040.signature_date_signed` is never set).
- **Open design question - the spouse**: one account holds both spouses today. The law wants each spouse to sign. Options:
  same sitting with a tick box that says so, or a one-time link to the spouse's own phone/email. See decision D-7.
- **Language risk**: the official text must not be reworded, so the plain-words line must sit **next to** it, clearly
  marked as an explanation.
- **Design now**: screen, wording, audit fields. **Wait**: the jurat version codes in the schema.

## A7. Pay our fee

- **What the user sees**: price, what it covers (federal return, each extra return such as a child's or a separate spouse
  return), promo/access code, card payment by a hosted processor page, receipt by email.
- **Rules**: no separate fee for direct deposit [V Pub 1345]. Advertising may say "Authorized IRS e-file Provider" but may not
  use IRS seals, and faster-refund claims must match IRS wording [V Pub 3112]. Payment processing itself is an allowed use of
  return data [V 301.7216-2(l)].
- **Missing today**: the "Pay by card" tab is a demo that says "captured (demo only - no charge made)"
  (`payment/payment-dialog.component.ts:243`); card number, expiry and CVV are typed into our own page (see P-2); no price is
  shown anywhere; `hasPaidAccess` is set by an access code but **nothing in the UI reads it** (grep), so there is no gate;
  no receipt; no refund policy.
- **Where to charge** is an owner decision (D-5): at filing (market norm [I]) lets people see their result first.
- **Design now**: fully.

## A8. Send

```
 Step 8 of 8  -  Ready to send
   2026 federal return - Maria and Ali Khan            Refund $1,284 to checking ****6789
   Signed by Maria and Ali today                       TaxBeans fee paid - receipt #20417
   [ Send my return to the IRS ]
   After you send it you can't change it. If something is wrong later, you fix it with an amended return.
```

- **Rules**: the timestamp that counts is when the transmitter's computer receives the return, in the **taxpayer's** time zone,
  provided the IRS receives it within two days [V Pub 4164]. The IRS is closed for sending from 26 Dec 2026 11:59 am ET until
  a January 2027 date not yet published [V MeF status page]; in early January the button must say "The IRS opens on <date>;
  we will send it then" and queue it.
- **Bulk-filing limits we must enforce**: Pub 1345 says no more than five returns from one software package or one e-mail
  address in one place, and ten per e-mail address / phone number in another [V - the publication contradicts itself; take
  five until the IRS clarifies]. One household here can already be 2 separate-spouse returns plus children's returns.
- **Missing today**: everything - submission record, frozen copy, queue, transmission.
- **Design now**: the screen, the frozen-copy and submission-record design. **Wait**: transmission (schema, ATS, or a partner).

## A9. Status tracking

- **Rules**: the IRS answers "within 24 hours", usually in minutes [V Pub 4164]. We must fetch the answer within two workdays
  and tell the taxpayer electronically within two workdays after that [V Pub 1345]. On acceptance we must give: the date
  accepted, the **Submission ID**, whether Form 8453 must be mailed and where, and that the return is not complete until it
  arrives [V Pub 1345]. An "acknowledged" transport status is **not** acceptance [V Pub 4164].

```
 Your 2026 federal return
 (o)-----------(o)-----------( )-----------( )
 Sent          IRS has it     Accepted      Refund paid
 12 Feb 4:31pm 12 Feb 4:33pm  usually within a day

 We'll email and text you as soon as the IRS answers. You can close this page.
 Submission ID 12345620270430000012 (keep this - the IRS may ask for it)
```

- **Missing today**: no email or text sending for product events at all (text is used only for sign-in codes); the bell shows
  a hard-coded count (`components/app.topbar.ts:116` `unreadCount = 10`) and the messages dialog falls back to sample
  messages (N-1).
- **Language risk**: "acknowledgment", "ACK", "pending". Use "Sent / The IRS has it / Accepted / Sent back".
- **Design now**: fully, including the email and text wording (never put SSN or amounts in an email).

## A10. If the IRS sends it back (rejection)

- **Rules**:
  - We must tell the user it was rejected, the date, "the definition(s) of the applicable business rule(s)", the steps to
    correct, and the paper-filing fallback [V Pub 1345].
  - A return sent on time and rejected is still on time if the corrected return is **accepted** "by the fifth calendar day
    after the due date" [V Pub 1345 / Pub 4164] - 20 April 2027 for a 15 April deadline [I - computed from the rule].
  - If it cannot be fixed, mail it "by the later of the due date of the return or 10 calendar days after the date the IRS
    gives notification that it has rejected" it, with an explanation of why it is late [V Pub 1345].
  - No new signature is needed if the fix changes total income or AGI by $50 or less and tax, withholding, refund or amount
    owed by $14 or less [V Pub 1345 - written for the general case; confirm it reads on online filing before relying on it].
  - Up to 100 errors can come back, each with a rule number, category, severity and text [V Pub 4164].
  - Duplicate-dependent rejects: since TY2024 the second return can be e-filed again if the primary taxpayer adds an IP PIN
    [V IP PIN FAQ Q6].

```
 The IRS sent your return back.  Nothing is lost - this is common and usually takes 5 minutes to fix.
 --------------------------------------------------------------------------------------------------
 What the IRS said (IND-031-04)
   "Last year's income figure for Maria doesn't match what the IRS has."
 What to do
   Look at line 11 of the 2025 return you actually filed (not an amended one).
   If you filed it late in 2026, try 0.                         [ Fix it now ] -> opens Step 5 at Maria's box
 You have until 20 April 2027 to send it again and still be on time.
   [ I can't fix this - help me print and mail instead ]
```

- **The translation table is our own work.** The IRS publishes plain explanations for some codes on its Free File Fillable
  Forms pages [V, e.g. IND-181-01]; the full rule list comes only with the developer package. Each rule we can trigger needs:
  plain sentence, likely cause, the screen and field to open, and whether paper is the only way out. Start with these
  [V unless marked]: IND-031-04 / IND-032-04 (last year's income or PIN does not match), IND-181-01 (IP PIN not valid),
  R0000-500-01 / R0000-503-02 / R0000-504-02 (name or SSN of taxpayer / spouse / dependent does not match), R0000-902-01
  (a return with this SSN was already accepted - possible identity theft: do **not** resend), IND-507-01 and IND-517-02
  (dependent already claimed), F8962-070 [S] (health-insurance form missing), F1040-164-01 [S] (Form 8862 needed).
- **Missing today**: all of it. The pieces we have: deep links from messages to screens (`data/flag-form-links.ts`).
- **Design now**: the screen, the deadline arithmetic, the table for the dozen codes above. **Wait**: the full rule list.

## A11. After acceptance

- **What the user needs**:
  - **The frozen return**: exactly what was sent, as PDF, for at least the 3 years the IRS says to keep records (6 or 7 in
    some cases) [V how-long-should-i-keep-records]. Today every compute overwrites the output tables
    (`efile_mapping_plan.md` gap 4), so "open my filed return" cannot exist yet.
  - Submission ID and acceptance date on the copy.
  - Links: Where's My Refund (works 24 hours after acceptance) [V]; what the mid-February hold means, if it applies.
  - If Form 8453 papers must be mailed: the filled Form 8453, the address (Austin, TX 73344-0254) and the "within 3 business
    days" rule; "DON'T SIGN THIS FORM" [V Form 8453 (2026)].
  - "The IRS may send you a letter asking you to confirm it was you (letter 5071C). That is normal; here is how to answer."
    [V identity verification page]
  - **Lock**: the filed year becomes read-only; changing anything starts an amended return.
  - **Next year**: carry-overs are already strong (21 bridges). Add: remember this year's AGI and signing PIN for next year's
    identity step (decision D-6: keep or delete the PIN), and offer estimated-tax reminders.
- **Design now**: all screens; the snapshot design.

## A12. Extension and amended return

- **Extension (Form 4868)**:
  - Can be e-filed; 5-day fix window if rejected; gives time to **file, not to pay**; interest runs from 15 April [V Topic 304,
    Pub 4164]. Making an electronic payment marked "extension" on the IRS site gives the extension with no form at all [V].
    Out of the country on the due date: two extra months automatically [V]. Fiscal-year filers must mail it [V].
  - TY2026 dates: due 15 April 2027 [V Form 8453 (2026)]; extended date 15 October 2027 [I - computed].
  - Today: the screen exists and prints the form but "doesn't send anything to the IRS". **The cheapest useful thing we can do
    before e-file exists** is to lead with "pay any amount on IRS Direct Pay and tick 'extension' - you are done" and offer
    the mailed form second.
  - Whether e-filing Form 4868 needs last year's AGI in every case or only when paying by bank debit: [NV] - schema will say.
- **Amended return (Form 1040-X)**:
  - E-file for the current and two prior years; up to three accepted per year; send the **whole** corrected return plus Form
    1040-X; refund by direct deposit possible; 8-12 weeks, up to 16 [V amended FAQ].
  - Whether the original must have been e-filed: the FAQ and Pub 4164 s.1.7.2.14 disagree [V both read]; assume yes.
  - The perjury text is different: "...I have filed an original return and that I have examined this amended return..." [V].
  - Today: a 1040-X preview component exists (`forms/form-tax-return-1040x.component.ts`) but was removed from the sidebar;
    there is no "what changed" flow. An amended return **requires the frozen original** to compute columns A/B/C - another
    reason the snapshot comes first.
  - "Superseding return" (a corrected return before the deadline): Pub 4164 contradicts itself for Form 1040 [V]; park until
    the schema is read.

---

# B. What cannot be e-filed, and the "print and mail" interim product

## B1. Returns that need paper, and when we can know it

| Case | Source | When we can tell the user |
|---|---|---|
| Fiscal-year or dual-status return | [V] Pub 4164 s.1.7.2 | First screens (we are calendar-year only: say so at sign-up) |
| Filer or family member needs an ITIN (Form W-7) | [V] ITIN page | Identification screen, the moment "no SSN yet" is known |
| Tax year older than 2024 (in 2027) | [V] Pub 1436 | Year selector |
| Must mail a paper that is not on Form 8453 | [V] Form 8453 | When the triggering input is entered |
| Papers that are on Form 8453 (Form 8332 release, Form 8283 appraisal, Form 1098-C, Form 8949 statements, 2848, 3115, 3468, 5713, 8858) | [V] Form 8453 (2026) | Still e-file: either upload the PDF or mail Form 8453 within 3 business days |
| Dependent already claimed by someone else, filer has no IP PIN | [V] IP PIN FAQ | Only after the reject; offer "get an IP PIN" or paper |
| Name / SSN mismatch that the SSA has not fixed | [V] R0000-504 text | After the reject |
| Primary under 16 who never filed | [V] PIN page | Date of birth |
| Fourth amended return for a year; amended return for a paper original | [V] FAQ / Pub 4164 | When "amend" is started |
| **Our own gap**: any return with one of the 48 forms stored only as preview maps (Schedule C, SE, E, F, Forms 4562, 8829, 8960 ...) | `efile_mapping_plan.md` gap 2 | When the scenario is ticked - on day one |
| **Our own gap**: forms we compute but do not save (8960, main 8936, 8995-A schedules, 8621, 8978) | same, gap 6 | Same |
| More copies than the IRS allows (e.g. 9 Schedule C, 51 W-2) | [V] accepted-forms list | When the extra copy is added |

Deceased taxpayer: e-file **is** allowed (name line "DECD", Form 1310 or a court certificate PDF) [V Pub 4164]. Foreign
address: allowed [V].

**How to tell the user early**: one persistent chip (A0) with three states - "Online filing: yes", "Online filing: yes, plus
one paper to mail or upload", "Print and mail" - each with a one-line reason and a link to the input that causes it. The
reason must never appear for the first time on the last step.

## B2. Is today's product usable end to end for mailing a return? **No.**

A careful user could print each form one by one and work the rest out from IRS instructions. A normal user cannot. What a
mailed return needs, and what we have:

| Need | Rule | Today |
|---|---|---|
| Only the forms in this return, in filing order | Order by "Attachment Sequence No.", statements last [V 2025 instructions] | All ~120 listed; alphabetical; printed one at a time |
| One PDF of the whole return | - | Missing (no merge, no zip) |
| Forms the IRS will accept on paper | Software-printed forms must match the official layout; they "must be approved by the IRS before being filed" unless fully compliant; plain white 8.5x11, black ink; a three-letter source code bottom-left of page 1 [V Pub 1167] | **Unknown and risky.** Print uses the browser on our HTML drawings (`utils/print-tax-form.ts`), which are substitute forms under Pub 1167. The `pdf-lib` export fills official IRS PDFs, which is the safe route - but several 2026 templates are IRS **drafts** (`docs/IRS-Forms/2026`, `--dft`), and a draft cannot be filed. Needs a form-by-form check. |
| Signature | "not valid unless signed"; both spouses on a joint return; date; occupation [V] | Occupation collected; no "sign here" guidance; no check that the printed copy has the signature block un-obscured |
| IP PIN on paper | Taxpayer's goes in the boxes by the signature [V] | Collected |
| W-2 copies | Attach Form W-2 (and 2439); Forms W-2G and 1099-R only if tax was withheld; with a W-2c also the original [V] | No guidance. We know exactly which statements have withholding, so the list can be exact |
| Payment | Cheque to "U.S. Treasury" with Form 1040-V, **not stapled** [V] | No Form 1040-V; no instructions |
| Where to mail | Depends on state and on whether a payment is enclosed (e.g. California: Ogden, UT 84201-0002 without payment; P.O. Box 931000, Louisville, KY 40293-1000 with) [V where-to-file page] | Missing. Needs a small table refreshed yearly |
| Proof of mailing | Postmark by the due date counts; certain FedEx/UPS/DHL services count; private carriers cannot deliver to P.O. boxes [V 2025 instructions; statute text NV] | Missing |
| What to expect | 6+ weeks to process; refund status after 4 weeks [V] | Missing |
| Refund by deposit even on paper | Bank details on lines 35b-d; no bank details now means a CP53E letter and delay [V] | Collected; the warning is missing |
| A record of what was mailed | - | Missing: no frozen copy, no "I mailed it on <date>" |
| Explanations and elections | Attach statements at the end | We have no store for free-text statements (plan gap 5) |

```
 Print and mail your return                                                     Step 3 of 4
 1. Print this file (17 pages, one side only, plain white paper)      [ Download return to mail (PDF) ]
 2. Sign and date page 2, in pen.   Maria signs here  ->  [picture of the box]   Ali signs next to it.
 3. Put these in front, clipped to page 1:    [ ] W-2 from Acme Corp (the copy marked "Copy B")
                                              [ ] 1099-R from Fidelity (it shows tax withheld)
 4. Your $812 cheque: payable to "U.S. Treasury". Put it with the payment slip (last page). Do NOT staple it.
 5. Mail to:        Internal Revenue Service
                    P.O. Box 931000, Louisville, KY 40293-1000        (address for California with a payment)
 6. Post it by Thursday, April 15, 2027. Ask the post office for proof of mailing.
    [ I mailed it on  __/__/____ ]   -> we lock this copy and keep it for you
```

**Honest note on the interim product**: IRS Free File Fillable Forms is free, federal-only and **does** e-file [V Free File
page]. A paid product that ends in an envelope is weaker than the free IRS option on the last step, even if it is far better
on every step before. Print-and-mail is a sound beta and a necessary fallback forever (B1), but it is hard to sell as the
main product [I].

---

# C. Everything else missing or weak

Format: `### ID title`, then Screen(s) | Kind | Severity | What the user sees | Why it hurts | Direction | Size | Blocks.
"Blocks": **Mail** = blocks a print-and-mail launch, **E-file** = blocks an e-file launch, **Paid** = blocks charging money,
**No** = can follow launch. Competitor statements are general market knowledge [I] unless a study file is cited.

## C1. Legal, trust and compliance

### L-1 Terms and Privacy policy links go nowhere; users agree to a document they cannot read
Screen(s): `auth/auth-shell.component.ts:38-39` (`href="#"` with the click cancelled); `auth/auth-sign-up.component.ts:65-67` |
Kind: Trust | Severity: **High** | Sees: footer links "Privacy policy", "Terms & conditions" that do nothing; a required tick
box "I agree to the Terms and Conditions" | Why: people are about to type SSNs and bank numbers; a dead privacy link is the
strongest "this is not real" signal on the site; an agreement to an unreadable text is also weak legally [I]. Pub 1345
standard 3 requires a written privacy and safeguards policy containing the sentence "we maintain physical, electronic and
procedural safeguards that comply with applicable law and federal standards", certified by a privacy-seal vendor acceptable to
the IRS [V] | Direction: real pages, dated and versioned; record which version each user accepted and when | Size: S to build,
plus a lawyer | Blocks: **Mail, E-file, Paid**.

### L-2 No 7216 position: we are legally a "tax return preparer" for data-use purposes
Screen(s): none | Kind: Trust | Severity: **High** | Rule: the definition includes "a person who develops software that is used
to prepare or file a tax return and any Authorized IRS e-file Provider" [V 26 CFR 301.7216-1(b)(2)]. Penalties: criminal
(s.7216) and $250 per improper use or disclosure (s.6713) [V] | What follows for the product:
- Allowed with no consent: preparing the return, improving and testing our software, US contractors who need the data and
  have been given written notice of these rules, payment processing, anonymous statistics (no cell from fewer than ten
  returns; no dollar amounts of refunds in marketing) [V 301.7216-2].
- **Needs consent**: marketing anything non-tax; passing data to a third party outside those cases; **any access from outside
  the United States**, including support or development staff abroad looking at a US server [V 301.7216-2(c)(2), 301.7216-3].
  SSNs must be masked for such access.
- Our statement upload sends documents to a cloud extraction service. A US-hosted contractor fits the contractor exception
  [I - my reading; no IRS example names OCR], but only with US processing and the written notice in the contract.
- Analytics (N-5) must be designed inside the "anonymous statistics" rule from day one.

Direction: a one-page data-use map (who sees what, where they sit); decide D-9 (any staff outside the US?); build the
consent screen pattern once | Size: S (map) + M (consent mechanism if needed) | Blocks: **Mail** (data-use map), **E-file**.

### L-3 IRS security standards for online providers are not yet evidenced
Screen(s): whole site | Kind: Trust | Severity: **High** for e-file | Rules [V Pub 1345]: (1) Extended Validation certificate,
TLS 1.2+; (2) **weekly** external vulnerability scans by a PCI-approved US scanning vendor, reports kept a year; (3) privacy
policy with seal (L-1); (4) "effective technologies to protect their website against bulk filing of fraudulent income tax
returns"; (5) domain registered with a US registrar, locked and **not private**; (6) report a security incident "not later
than the next business day". Also the FTC Safeguards Rule: written security programme, a named responsible person, encryption
at rest and in transit, multi-factor sign-in for anyone reaching customer data, yearly penetration test, incident plan,
notice to the FTC within 30 days for an event touching 500+ people [V 16 CFR 314.4]; firms under 5,000 customers are excused
from some parts [V 314.6] | Today: user sign-in has a second factor (good); bank numbers are stored unencrypted
(`efile_mapping_plan.md` Q6); the rest is outside the code and I could not check it | Direction: a compliance checklist with an
owner per line; a public "Security" page that states only what is true | Size: M-L (mostly non-code) | Blocks: **E-file**;
encryption of bank numbers and SSNs should also come before **Mail** in my view.

### L-4 No accessibility statement and no accessibility pass
Kind: A11y | Severity: Medium | Rule: no regulation forces WCAG on private sites, but the Justice Department's position is that
the ADA covers business websites [V ada.gov guidance, non-IRS] | Why: tax sites attract accessibility complaints [I];
keyboard and screen-reader users cannot use the IRS-layout form screens unless every box is labelled | Direction: target WCAG
2.1 AA on the personal input screens and the File path first; publish a statement with a contact | Size: M | Blocks: No (but
build the File path right from the start).

### L-5 No "who we are" - company name, address, contact
Kind: Trust | Severity: Medium | Sees: the sign-in page and footer ("Tax Year 2026 | Built <date>", `components/app.footer.ts`)
name no company | Why: users check this before typing an SSN; IRS advertising rules assume an identifiable provider |
Direction: footer with company, links to Terms/Privacy/Security/Contact; remove the build stamp from the customer view |
Size: S | Blocks: **Paid**.

## C2. Money: pricing, checkout, receipts

### P-1 No price anywhere, and no paywall
Screen(s): `payment/payment-dialog.component.ts`; `PaymentResource.java` | Kind: UX / Trust | Severity: **High** | Sees: profile
menu > "Payment" > tabs "Enter code" / "Pay by card", with no amount, no product name, no reason to pay | Why: the user cannot
tell what is free, what costs money or when they will be charged; in code `hasPaidAccess` is set but never read by the UI, so
paying changes nothing | Direction: a public pricing page; the price repeated at A7; one clear gate (D-5) | Size: M | Blocks:
**Paid**.

### P-2 Card details are typed into our own page
Screen(s): `payment/payment-dialog.component.ts:60-95, 243` | Kind: Trust | Severity: **High** | Sees: "Cardholder name", "Card
number", "Card expiry", "CVV" with a drawn card; "Pay now" answers "Card ending in **** 1234 captured (demo only - no charge
made)" | Why: a live site must never show a card form that does nothing; and handling raw card numbers ourselves brings the
full card-industry security burden [I]. Use the processor's hosted fields or hosted page so card data never touches our
servers | Direction: remove the demo tab from any public build now; integrate a hosted checkout later | Size: S (remove) / M
(integrate) | Blocks: **Paid** (and remove before any public **Mail** beta).

### P-3 No receipt, refund policy, promo handling, or failed-payment path
Kind: UX | Severity: Medium | Direction: emailed receipt, "Payments" history in the account, a written refund rule (e.g. full
refund if the IRS never accepts the return), access codes shown as "promo code" inside checkout rather than a separate tab |
Size: M | Blocks: **Paid**.

## C3. Scope of the product

### S-1 No state returns - the largest gap against the market
Kind: UX / product | Severity: **High** | Facts: most states tax wages; nine do not (commonly listed: AK, FL, NV, NH, SD, TN,
TX, WA, WY) [NV from a primary source this session]. State returns travel through the same IRS system but each state has its
own schema, its own testing and approval, and can be sent "linked" (accepted only if the named federal return was accepted)
or "unlinked" (on its own) [V Pub 4164 s.3.2-3.3]. Some states require driver's-licence details from software
(New York [V]) | How competitors handle it [I]: the federal data flows into the state return, the user answers a few
state-only questions, the state is sold as an add-on per state, and both are sent together | What federal-only means, said
plainly: a filer in a taxing state finishes with us and then has to do the state return somewhere else, typing everything
again. Many will simply choose a product that does both. Federal-only is workable for (a) people in no-tax states, (b) a
beta, (c) users we send to their state's own free portal. Free state portals exist in a growing number of states (Maryland,
Colorado, New Jersey confirmed in trade press; California, Illinois, Oregon and others [S]) | Direction: decide D-2. If
federal-only: ask the state on day one, say honestly "TaxBeans does your federal return. For <state> you will file
separately - here is the state's free site", and produce a **state hand-off sheet** (the federal numbers a state return
starts from). Building even one state is **L**; a handful of big states is a multi-season programme | Blocks: not
technically; commercially it decides who the customer is.

### S-2 Estimated-tax payments for next year: no vouchers, no schedule, no reminders
Kind: UX | Severity: Medium | Facts: needed when a filer expects to owe $1,000 or more; safe amounts are 90% of this year's tax
or 100% of last year's (110% if last year's AGI was over $150,000) [V Form 1040-ES (2026)]; due dates for 2027 fall on 15 Apr,
15 Jun, 15 Sep 2027 and 18 Jan 2028 [I - computed]. Up to four payments can ride with the e-filed return as bank debits [V] |
Today: an earlier decision put the voucher PDF out of scope because it is not filed with the return (`outstanding.md` line
1762). That rule is right for the return itself but leaves a self-employed or retired user facing a penalty next year |
Direction: a "Next year" page after filing: four suggested amounts, how to pay on the IRS site, optional calendar file /
email reminders; add the bank-debit option when e-file exists | Size: M | Blocks: No.

### S-3 No pay-cheque withholding helper (Form W-4)
Kind: UX | Severity: Low | Why: a big refund or a big bill both mean the withholding is off; competitors turn that moment into
a W-4 suggestion [I] | Direction: after the summary, one line "Want a smaller refund and bigger pay cheques?" linking to the
IRS Tax Withholding Estimator; build our own only later | Size: S (link) | Blocks: No.

### S-4 Dependents' own returns and separate spouse returns have no filing story
Kind: UX | Severity: Medium | Today: the engine supports a child's own return and two separate-spouse returns
(`db_inventory.md` return kinds). Each is its **own** submission with its own signer, PINs, refund account, fee and status |
Why: the File path must be per return ("3 returns in this household: Maria (ready), Ali (2 things to fix), Sam (ready)"); who
signs a child's return needs the IRS instructions wording before any copy is written [NV]; the per-e-mail return limit (A8)
applies | Direction: a household filing dashboard above the per-return File path | Size: M | Blocks: **E-file** for those
households; for Mail it needs at least per-return print packs.

### S-5 Spouse participation: one login for two signers
Kind: UX / Trust | Severity: Medium | Today: one account, a Spouse tab | Why: each spouse must sign (A6); for couples filing
separately one shared login is a privacy problem | Direction: D-7 | Size: M | Blocks: E-file needs at least the "same sitting"
version.

### S-6 Amended returns and prior-year returns
Kind: UX | Severity: Medium | Today: a year selector exists; no amend flow (A12) | Direction: after the frozen copy exists, a
"Fix a return I already filed" guided flow showing what changed | Size: L | Blocks: No (but say so on the pricing page).

### S-7 Spanish
Kind: Language | Severity: Medium | Facts: the IRS publishes Form 1040 in Spanish and an e-fileable language-preference form
(Schedule LEP) [V] | Today: no translation framework in use (only the default `extract-i18n` builder entry in `angular.json`);
all text is in templates and in about 100 help files under `data/` | Why: a large share of this market [I]; retrofitting
later is costly because strings are inline | Direction: decide D-10; even if "later", keep the text of new File-path screens
in one place per screen | Size: L | Blocks: No.

## C4. Finding one's way

### W-1 No return summary or running refund figure
(Described in A2.) Kind: UX | Severity: **High** | Today the only result is the Form 1040 preview | Why: the one number every
user wants is not shown in words anywhere; both studied competitors close on a final review and a tax summary
(`ux-research/cross-product-patterns.md` line 46) | Direction: summary page first; a header figure after each compute second
(label it "so far" until inputs are complete) | Size: M | Blocks: **Mail** (people will not mail a return they cannot read).

### W-2 No single "ready to file" state
Kind: UX | Severity: **High** | Today: "Your checklist" + "Compute return" + "Compute anyway" | Why: nothing tells the user
"you are done"; overrides are all-or-nothing and unrecorded; messages are not stored (A1) | Direction: A1 | Size: M | Blocks:
**Mail, E-file**.

### W-3 No search
Kind: UX | Severity: Medium | Sees: a long sidebar sorted by label | Why: non-experts think "I sold my house", "student loan",
"Venmo", not "Form 8949" | Direction: one search box over screens, statements, help topics and return forms, with a synonym
list in plain words; results say what each screen is for | Size: M | Blocks: No.

### W-4 Help is per screen only; no help centre, glossary or "why is this number what it is"
Kind: UX / Language | Severity: Medium | Today: a help modal per screen from `data/*-help.ts` | Missing: a browsable help
centre (also reachable signed-out), a glossary with hover definitions for unavoidable words (AGI, dependent, withholding,
credit vs deduction), and "explain this line" on return forms | Size: M | Blocks: No.

### W-5 Onboarding does not ask about the user's year in plain words
Kind: UX | Severity: Medium | Today: "Last year 1040 -> Select tax scenarios -> Select statements -> Your checklist" | Gap: no
"what happened this year" (married, baby, moved state, bought a home, new job, started a side business, lost a family
member), no state question, no eligibility result (A0), no "papers to gather" list | Size: M | Blocks: No.

### W-6 Progress and completeness
Kind: UX | Severity: Medium | Today: the checklist shows Start / Finish / Review per row | Gap: no overall "about 70% done, 2
screens left", no time estimate [from code; the browser reviewer should confirm what the sidebar shows] | Size: S-M |
Blocks: No.

### W-7 Import from other products
Kind: UX | Severity: Medium | Today: last year's Form 1040 PDF upload fills blanks (a real strength). Gaps: carry-forwards
that live on other forms and worksheets (capital-loss carry-over, depreciation, passive losses) come only from our own prior
year or hand entry; no import of competitors' data files; no direct download from banks or brokers | Direction: say on the
upload screen exactly what was and was not picked up, with a short "also bring forward" list | Size: S (copy) to L (more
extraction) | Blocks: No.

## C5. Account and data

### AC-1 Cannot change the sign-in email
Screen(s): `account/account-dialog.component.ts:92-95` | Kind: UX | Severity: Medium | Sees: "Email address" read-only, hint
"This is the email you sign in with." | Why: people lose work mailboxes; the account will hold years of returns | Direction:
change with password + text code + a notice to both addresses | Size: S-M | Blocks: No.

### AC-2 No "delete my data" and no "download my data" for the user
Kind: Trust | Severity: **High** | Today: backend has `DELETE /api/user-data/reset` and `GET /api/user-data/snapshot`; no screen
uses them; there is no "close my account" | Why: privacy laws in several states give these rights [I]; users ask before
trusting a new brand. Note the tension: once a return is filed we should keep the filed copy and the submission record
(transmitters keep acknowledgment files to the end of the calendar year [V Pub 1345]; users need copies for 3+ years) - so
"delete" must explain what is kept and why | Size: M | Blocks: **Paid**.

### AC-3 No archive of filed returns across years
Kind: UX | Severity: Medium | Today: year selector in the top bar | Gap: a "My returns" page: year, status (in progress / mailed
/ accepted), refund, download. Depends on the frozen copy | Size: M | Blocks: **E-file**; wanted for Mail.

### AC-4 Account recovery when the phone is lost
Kind: UX / Trust | Severity: Medium | Today: password reset by email; a phone change needs a code sent to the **old** phone
(`account-dialog`, step "verify", target "current") | Gap: lost phone = locked out, possibly in deadline week | Direction:
recovery codes at enrolment, or a support-assisted identity check with a waiting period; not email alone (the IRS text notes
email should not be the second factor [V Pub 1345]) | Size: M | Blocks: **Paid**.

### AC-5 Session time-out gives no warning
Screen(s): `service/inactivity.service.ts`, `app.settings.ts` (1 hour) | Kind: UX | Severity: Low-Medium | From code: no
"you will be signed out in 2 minutes - stay signed in?" text found | Why: unsaved input on a long screen is lost | Size: S |
Blocks: No. (No public IRS number for customer session length was found [NV].)

### AC-6 No sign-in history or "new device" notice
Kind: Trust | Severity: Medium | Why: the IRS expects providers to capture device and IP at submission and to watch for
fraud patterns [V Pub 1345]; users expect "we noticed a new sign-in" emails | Size: M | Blocks: E-file (capture), No (notice).

## C6. Communication, support, measurement

### N-1 The bell shows a made-up number and sample messages
Screen(s): `components/app.topbar.ts:116` (`unreadCount = 10`); `messages/messages-dialog.component.ts:17` ("Sample messages
shown when the backend has no messages yet") | Kind: Trust | Severity: **High** (from code, not seen live) | Why: a new user
sees "10" unread and messages that are not theirs | Direction: real count, a true empty state | Size: S | Blocks: **Mail,
Paid**.

### N-2 No emails or texts for product events
Kind: UX | Severity: **High** for e-file | Needed: welcome; receipt; "sent"; "accepted"; "sent back - action needed"; deadline
reminders (15 April, the 5-day fix window, 15 October); estimated-tax dates; "your saved return is waiting". Telling the user
within two workdays of the IRS answer is an IRS duty [V Pub 1345] | Rules of thumb: no SSN, amounts or attachments in email;
links land on sign-in | Size: M | Blocks: **E-file**.

### N-3 Support has no channels, hours or promise
Screen(s): `support/support-dialog.component.ts:36, 56` | Kind: Trust | Severity: Medium | Sees: "How can we help? Tell us what's
going on and we'll get back to you." then "A member of our support team will respond shortly. We'll reach you at the contact
information on your account." | Why: "shortly" on 14 April is not an answer; the user cannot see past requests and replies in
one place; no help without signing in (locked-out users); a user with a returned return needs priority | Direction: stated
hours and reply time, request history, a signed-out contact form, a public status page, context attached automatically
(screen, return, reject code) | Size: M | Blocks: **Paid**.

### N-4 Support staff tooling as it touches users
Kind: Trust | Severity: Medium | Today: support dashboard, user enable/disable, access grants, audit log, admin notices | Gaps:
no "view as user, read-only, with the user's permission and an audit entry"; nothing technical stops staff outside the US
from opening return data (L-2); no look-up by Submission ID | Size: M | Blocks: E-file.

### N-5 No measurement of where users struggle
Kind: UX | Severity: Medium | Today: no analytics library in `package.json`, `index.html` or `app.config.ts` | Needed: funnel
(sign-up -> first statement -> first compute -> ready -> filed -> accepted), time per screen, drop-off screen, most-hit
messages, reject-code counts, help opens, searches with no result | Constraint: stay inside the 7216 "anonymous statistics"
rule (L-2); no session-recording tool that captures field values | Size: M | Blocks: No, but launching without it means not
knowing where people give up.

### N-6 No user-testing plan
Kind: UX | Severity: Medium | Proposal: five ordinary filers per round, three rounds before launch, each with a paper packet
(a W-2, a 1099, a child, a mortgage); tasks: "find out your refund", "fix what the app says is wrong", "get it ready to
mail"; measure completion, time, wrong turns, words they did not understand. Run one round on the File-path wireframes before
any of it is built | Size: S per round | Blocks: No.

## C7. Smaller items

| ID | Item | Why it matters | Size | Blocks |
|---|---|---|---|---|
| X-1 | Browser support notice | Unsupported browsers fail silently; there is a phone warning only (`components/mobile-warning.component.ts`: "Best on a larger screen") | S | No |
| X-2 | Fraud controls beyond sign-in | Bulk-filing protection is an IRS standard [V]; limits per e-mail/phone (A8); the same bank account on many returns; firms sending more than 2,000 returns report patterns to the IRS weekly [V Pub 1345] | M | E-file |
| X-3 | Audit trail visible to the user | "What I confirmed" list with dates (A1); who signed when | S-M | E-file |
| X-4 | Print privacy | Full SSN on every copy; offer a masked "copy to share with a lender" [I] | S | No |
| X-5 | Public website | The app routes are only auth, app and admin (`app.routes.ts`): no home, pricing, supported forms, security or help pages | M | Paid |
| X-6 | "What we support" page | Honest list of covered situations and those that mean paper or "not supported"; the scenario catalogue (`data/tax-scenarios.ts`) can generate it | S | Mail |
| X-7 | Deadline awareness | A countdown from March and "running late? get an extension in 2 minutes" | S | No |
| X-8 | IRS letters after filing | A small "I got a letter from the IRS" help flow (5071C identity check, CP53E bank details) [V both exist] | S | No |
| X-9 | Third-party designee and election-fund questions | They are separate sidebar screens today; they are one-line questions that belong on the File path | S | No |
| X-10 | Accuracy promise | Competitors promise to pay penalties caused by their calculation errors [I]; the owner must decide what TaxBeans promises (D-11) | S (decision) | Paid |

---

# D. Order of work and owner decisions

## D1. For a "print and mail" launch (each line depends on those above it)

1. **Truthful site basics**: real Terms and Privacy pages; company identity; remove the demo card tab, the fake bell count
   and the sample messages (L-1, L-5, P-2, N-1).
2. **Data protection minimum**: encrypt bank numbers and SSNs at rest; data-use map; the answer to D-9 (L-2, L-3).
3. **Saved check results**: store messages and each "this is right" confirmation per return and year (A1, W-2).
4. **Production form list**: only this return's forms, in filing order; hide "Show all fields".
5. **Filing-grade PDFs**: every form in the pack produced on a final (not draft) IRS template or a Pub 1167-compliant print;
   one merged PDF in attachment order; zip (A3, B2). *This is the item whose size is least known: M to L.*
6. **Summary page** (A2).
7. **Final check gate** (A1) - "ready to file".
8. **Mailing pack**: sign-here guidance, W-2 / 1099-R attach list, Form 1040-V, address table, deadline, what to expect (B2).
9. **Frozen copy + "I mailed it on"**: lock the year, keep the PDF, "My returns" page (A11, AC-3).
10. **Eligibility chip and "what we support" page** (A0, X-6); the state hand-off sheet if federal-only (S-1).
11. **If the beta is paid**: price page, hosted checkout, receipt, refund rule (P-1 to P-3); delete/download my data (AC-2);
    support promise (N-3).

## D2. For an e-file launch (on top of D1)

1. **IRS standing**: the e-file application (the IRS "may take up to 45 days"; principals are fingerprinted and
   suitability-checked and must be US citizens or lawful permanent residents) [V Pub 3112]; decide transmit-ourselves or
   partner (D-1). Security standards evidenced (L-3).
2. **Read the schema** (plan phase 1) - the package is in the e-Services mailbox.
3. **Foundations**: document ids, stable copy ids, the frozen "as filed" copy with Submission ID, submission and answer
   records (plan phase 2). Design the D1-9 frozen copy now with this in mind so it is built once.
4. **Signing inputs and screens**: A5, A6; dependents' IP PINs; bank-debit payment (A4).
5. **IRS acceptance pre-checks** in the final check (A1).
6. **XML for the supported form set**, then the 48 preview-only forms in order of how common they are (plan phases 4-6);
   until each is done the eligibility chip routes those returns to print and mail.
7. **Attachments**: PDF upload store and the Form 8453 pack (plan phase 7).
8. **Sending, status, notices, the returned-return screen and its translation table** (A8-A10, N-2).
9. **IRS testing**: pass the test scenarios with no rejects; a communication test too if we transmit ourselves [V Pub 1436].
   Note: Pub 1436 says testing opened **13 October 2026** [V]; `efile_mapping_plan.md` says 12/13/2026 - check which is right.
10. **Fraud limits, device capture, support tooling** (X-2, AC-6, N-4).
11. Later: e-filed extension, amended return, state returns.

Realistic reading [I]: the plan estimates 4-6 months of build for all documents, before IRS approval and testing. E-file in
the season that opens in January 2027 is not reachable. The earliest sound target is the 2028 season (TY2027 returns), with
TY2026 as a print-and-mail beta and the schema work on TY2026 forms as the rehearsal.

## D3. Decisions for the owner (plain words, each with an example)

- **D-1. Do we send returns to the IRS ourselves or through a partner company?** Ourselves means passing IRS suitability
  checks and yearly tests and running a sending system; a partner means a fee per return and a contract. *Example: Maria
  presses Send. Either our server talks to the IRS, or it hands her return to the partner, who does.* (Also in the e-file plan.)
- **D-2. Federal only, or state returns too - and if federal only, for whom?** *Example: Maria lives in Texas (no state income
  tax) and is fully served. Ali lives in California: with federal-only he finishes with us and must then go to California's
  own site and type his numbers again. Do we (a) accept that and tell him on day one, (b) sell only to people in no-tax
  states at first, or (c) commit to building the biggest states?*
- **D-3. Is "print and mail" something we sell, a free beta, or only the fallback?** *Example: a free IRS tool already lets
  people fill in forms and send them online. If Maria pays us $30 and still has to buy a stamp, is that the offer we want
  in 2027?*
- **D-4. Which launch year?** *Example: "a TY2026 print-and-mail beta with invited users in spring 2027, e-file for TY2027 in
  January 2028" versus "wait and launch complete".*
- **D-5. When does the user pay, and for what?** *Example: Maria works for free until the summary shows her $1,284 refund, and
  pays when she downloads the mailing pack or presses Send. Or she pays at sign-up. Does a second return in the household
  (her son's) cost extra?*
- **D-6. How long do we keep sensitive numbers?** *Example: after the IRS accepts Maria's return we show her account as
  ****6789, delete her signing PIN, and keep this year's income figure so next year's identity step is pre-filled.* (Also in
  the e-file plan.)
- **D-7. How does the spouse sign?** *Example: Ali sits next to Maria and types his own PIN on her screen, ticking "Ali is
  here"; or Ali gets a text link and signs on his own laptop. The second is safer and takes longer to build.*
- **D-8. Do we take the IRS payment by bank debit inside the return?** *Example: Maria owes $812, picks 15 April, and the IRS
  takes it that day. Otherwise we show her how to pay on the IRS site herself.* (Also in the e-file plan.)
- **D-9. Will anyone outside the United States - staff, contractor, support - ever open customers' return data?** *Example: a
  developer abroad looks at Maria's return to fix a bug. US rules require Maria's written consent first, with her SSN
  hidden. If the answer is "yes, sometimes", we need that consent screen and SSN masking in the support tools; if "never",
  we must enforce it technically.*
- **D-10. Spanish: now, later or never?** *Example: if "later", every new screen keeps its text in one place so it can be
  translated without rebuilding the screen.*
- **D-11. What do we promise if our calculation is wrong?** *Example: the IRS charges Maria a $120 penalty because of our
  mistake. Do we pay it, refund her fee, or promise nothing?*
- **D-12. What happens to a user whose return we cannot e-file because one of our forms is not ready?** *Example: Maria has a
  small business (Schedule C). Do we say on day one "this year you will print and mail", or turn her away until it is
  ready?* (Also in the e-file plan.)
- **D-13. Estimated-tax help: revisit the earlier "not filed with the return, so out of scope" decision?** *Example: Ali is
  self-employed; without four payments during 2027 he gets a penalty next April. We could give him the four amounts and
  dates.*
- **D-14. Do users upload IRS-required papers as PDFs, or mail them with the cover sheet (Form 8453)?** *Example: Ali, the
  parent the child does not live with, has a signed release (Form 8332) from his ex-spouse.* (Also in the e-file plan.)

---

# Top 10

1. **There is no way to file at all** - neither online nor a guided mail pack. The product ends at form previews (A, B2).
2. **Paper-ready forms are unproven**: browser prints of our drawn forms fall under the IRS substitute-form rules, and some
   2026 templates are drafts (B2, D1-5).
3. **No frozen copy of what was filed or mailed, and check results are not saved** - the base everything else stands on
   (A1, A11).
4. **No state returns**, and no decision or honest message about it (S-1, D-2).
5. **Trust basics are broken**: dead Terms/Privacy links behind a required tick box, a demo card form, a made-up unread
   count and sample messages (L-1, P-2, N-1).
6. **No plain summary of the result** - the refund or amount owed is never shown in words (A2, W-1).
7. **Signing and identity data are not collected** (signing PIN, last year's income per signer, dependents' IP PINs, perjury
   consent, signature date), and paying a balance due has no path (A4-A6).
8. **The legal position on data use and security is unwritten** (7216, FTC Safeguards, the six IRS standards, unencrypted
   bank numbers) (L-2, L-3).
9. **No price, no gate, no receipt; no delete/download of one's data; support without a promise** (P-1, AC-2, N-3).
10. **Users are told too late**: no early "can I file online?" answer, no translation of IRS reject codes, no emails
    (A0, A10, N-2).

# What I did not cover

- The live app: nothing here was seen in a browser; every "today" statement is from source code or the e-file plan files.
- Whether each of the ~120 return-form outputs meets Pub 1167 or uses a final IRS template - flagged, not audited.
- Infrastructure facts behind L-3 (certificate type, scans, domain registration, hosting) - outside the code I read.
- State-by-state rules, schemas, ID requirements and free portals beyond the few verified; the nine-state list is unverified.
- The real TY2026 schema and business rules (not public); the full reject-code list; the exact signature-block wording for
  online filers (an image in Pub 4164); whether an e-filed Form 4868 always needs last year's income figure.
- Pub 4164's contradictions on superseding returns and on amending a paper-filed original, and Pub 1345's five-versus-ten
  return limit - reported, not resolved.
- Competitors' current prices and features (statements about them are general knowledge, marked [I]).
- State privacy laws, sales tax on our fee, card-industry rules, insurance - named only where they touch a screen.
- Payment-plan (Form 9465) and injured-spouse flows in detail; military, abroad and disaster-area deadline variants.
- Wording, layout and spacing of existing screens - other reviewers' areas.
