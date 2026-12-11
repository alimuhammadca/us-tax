# UI/UX review and improvement plan (2026-12-10)

Goal: a US filer finishes a correct return faster, with fewer wrong turns, and trusts the product enough to pay for it.

## Fixed rules
- Statement screens (Form W-2, 1099s, 1098s...) and tax return forms keep their layout. Everything around them can change: how you find them, add them, upload, move between them, get help, print.
- IRS wording decides what a tax term means. Plain language explains it; it never changes it.
- Nothing is redesigned without the owner seeing a before/after first.

## Step 1 - Decide what "better" means (baseline)
Six reference households, used for every measurement and every competitor comparison:
1. Single, one W-2.
2. Married filing jointly, two W-2s, two children.
3. Self-employed (Schedule C) with a home office.
4. Retiree (Social Security, pension, IRA).
5. Investor (1099-B, dividends, a rental).
6. Married filing separately / head of household split.

For each, measured today and after each change:
- minutes to a computed return; screens visited; fields seen vs fields actually needed; clicks
- times the user is blocked or warned, and whether the message says what to do
- reading grade of every text the user sees
- wrong turns (opening a screen that turns out not to apply)

## Step 2 - Inventory
One row per screen (about 458 screen components: personal input screens, statement screens, 106 tax return previews) plus the shell, sign-in, account, payment, support and messages. For each: who sees it, when, how many sections / sub-sections / fields, how many help texts, last review date.

## Step 3 - Review: what I look at
A. Outer shell and first impression
- start page, sign-up, sign-in and the text-code step, "Get started"
- top bar, sidebar (Statements, Incomes, Deductions, Personal, Tax Return), person tabs, Compute return, warnings panel
- dialogs, loading overlay, empty states, error states, idle sign-out, payment, support, messages, profile

B. The journey
- does the user always know what to do next, what is left, and when they are done?
- how many sidebar items a simple filer sees vs needs
- order of work vs the order people actually have their papers in
- what happens after Compute return: refund / amount owed, warnings, how to fix them

C. Every input screen, section, sub-section and field (existing screen-review-checklist.md, extended)
- screen: one-line purpose, does it apply to me, question order, length, what can be skipped
- sections: grouping, titles, reveal-on-answer, repeated rows (add / remove / clear)
- fields: label, hint, example, format ($, %, dates, SSN), default, required mark, when and how errors show, what was filled in from a statement, keyboard order
- actions: Prev / Save / Next, save feedback, unsaved-changes prompts

D. Language (labels, notes, help, warnings, errors)
- reading grade, sentence length, jargon, undefined terms, IRS form named on first mention
- one word per idea across the app (for example taxpayer / you / head)
- every warning says what happened, why, and what to do next
- help: is it needed at all, or does it cover for an unclear label?

E. Around statements and tax return forms (layout untouched)
- finding and adding a statement, upload and the review of what was read, several copies, owner picker
- moving between return forms, "where did this number come from", print / PDF

F. Visual design
- type scale, spacing, colour, contrast, density, button hierarchy, icons
- consistency across all screens; laptop, tablet and phone widths

G. Accessibility (WCAG 2.1 AA): keyboard, focus, screen-reader names, contrast, error announcements, 200% zoom.

H. Trust and money moments: price, refund / amount owed display, security cues, review before filing, what happens to my data.

I. Speed as felt: load times, how often the overlay blocks, progress while computing.

## Step 4 - How the review is done
1. Live walk-throughs of the six households in the browser, screenshots at desktop and phone width, timed.
2. Automated sweep of every screen for what a script can measure: field counts, label and help length, reading grade, missing labels, contrast, keyboard order, accessibility rules.
3. Screen-by-screen review in batches by sidebar section, several reviewers in parallel, same checklist, every finding logged with screen, severity, effort and a suggested fix.
4. The owner sees a sample of findings early, so the bar is agreed before all screens are reviewed.

## Step 5 - Competitors
- Already studied: TurboTax Deluxe 2024 and H&R Block 2025 desktop (C:\us-tax\ux-research, 222 and 249 screens walked).
- To add: the current web products US filers actually compare - TurboTax Online, H&R Block Online, FreeTaxUSA, TaxAct, TaxSlayer, Cash App Taxes.
- Same six households where a product lets you start free; public pages and help centres otherwise. No real filing.
- Compared on: sign-up, navigation model (interview vs forms), question wording, document import, progress, error check and review, refund display, help, price presentation, phone experience.
- Output: a table of patterns to adopt, adapt or avoid - and where this product can be different (fast for people who know their papers; every number traceable to a form).

## Step 6 - Improvement plan (the deliverable)
1. Design principles (short, testable).
2. Design-system refresh: colours, type, spacing and shared components, so one change reaches every screen.
3. Shell: two or three mock-ups of navigation and progress for the owner to choose from.
4. Screen templates: one pattern each for yes/no gate, repeated rows, long form, statement wrapper, return-form wrapper.
5. Plain-language guide and glossary, then a rewrite of labels, notes, help and warnings.
6. Backlog ranked by time saved per effort: quick wins, structural changes, later.

## Step 7 - Rollout
Shell first, then templates, then screens in order of how many households hit them. Each change has a unit test and e2e, a before/after screenshot, and is measured against the Step 1 baseline.

## Decisions needed from the owner before starting
1. Who is the main customer: simple W-2 filers, or people with complex returns who know their forms?
2. Is a phone-size layout a goal for launch, or laptop first?
3. Is the navigation model open (guided questions vs today's list of screens), or must the list stay?
4. Are brand, name and colours open to change?
