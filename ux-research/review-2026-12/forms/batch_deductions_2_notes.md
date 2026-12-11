# Batch deductions_2 - cross-form notes (2026-12-11, analysis only)

Forms (family-head tab, spouse copies noted inside each file): Education credits (8863), Small employer retirement plan
credits (8881), Investment interest (4952), Earned income credit, Clean hydrogen production credit (7210), Credit for tax
credit bonds (8912), Disabled access credit (8826), Electric vehicle credit (8834). One JSON each under `forms/json/`.

## Scores (1 poor - 5 good)

| Form | layout | language | sections | flow | speed | relevance | consistency | sum |
|---|---|---|---|---|---|---|---|---|
| Small employer retirement plan credits | 2 | 2 | 3 | 3 | 3 | 2 | 2 | 17 |
| Disabled access credit | 2 | 3 | 2 | 3 | 3 | 2 | 2 | 17 |
| Education credits | 2 | 3 | 3 | 2 | 2 | 3 | 3 | 18 |
| Investment interest | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 19 |
| Clean hydrogen production credit | 3 | 3 | 3 | 3 | 3 | 1 | 3 | 19 |
| Electric vehicle credit | 4 | 1 | 4 | 3 | 4 | 1 | 3 | 20 |
| Credit for tax credit bonds | 3 | 2 | 3 | 3 | 4 | 2 | 3 | 20 |
| Earned income credit | 2 | 3 | 3 | 3 | 4 | 3 | 3 | 21 |

Education credits matters most: it is the only long form here that ordinary filers use, and its speed and flow scores are
the lowest in the batch.

## Patterns seen on most or all eight

1. **Single-question gate card.** Seven of eight open with a full-width card holding one yes/no and a Clear button, titled
   "The credit" / "The credits" / "Claiming the credit" / "Released credit" / the page title again (S10). Earned income
   credit has no gate (owner decision) and is better for it.
2. **Relevance is decided by the user, not the app.** Five of the eight are for business owners or rare holders (8881, 8826,
   7210, 8912, 8834) and are listed for every person, twice (spouse copy). Four of those components already read the fact that
   would hide them (business list via `loadActivityNames`, Form 1097-BTC entries). Only Bond credit uses it, to pre-answer
   its gate.
3. **Gates that ask for a judgement or a form.** "Are you claiming an education credit...?", "...a retirement plan ... that
   qualifies for these credits", "Does Form 8582-CR allow you a qualified electric vehicle passive activity credit...?".
   The good ones ask a fact: Bond, Hydrogen, Disabled access, Investment interest (though that one is a double question).
4. **No result on the page.** Education, Investment interest, Earned income credit, Disabled access and Electric vehicle show
   no credit / deduction figure. 8881 and Hydrogen do, in form-line words ("line 8", "Form 7210 line 12"); Bond shows it as
   a note under an input. Earned income credit's estimate was removed on purpose - a computed-return result would be safer.
5. **A computed $0 never says why.** 8881 (pension plan, over 100 employees, plan year too late), 8826 (business too large,
   cost of $250 or less), Bond (issued after 2017 - this one does warn, in small amber text), Earned income credit (income over
   the limit).
6. **Verdict lines do not collapse anything.** "Then you can't take the credit." (EIC), "No education credit is allowed for
   this student", "Issued after December 31, 2017: no credit for this bond." appear as small amber text while every other
   question stays open and stays on the "Still to answer" list.
7. **Three note styles, two of them unstyled in some components.** `section-instructions` is very pale grey (EIC status
   lines, Investment interest, Bond, Hydrogen Form 7220 note - S22). `pointer-note` / `auto-answer-note` are styled in
   Education only; in 8881 and Investment interest they fall back to body text and render larger and darker than the labels
   (seen in the screenshots). `p.sub-title` in Hydrogen has the same problem.
8. **Information in placeholders.** "Same as carried over", "Figured from Schedule D", "From your statements: ..."
   (Investment interest); "YYYY-MM-DD" on every date (Hydrogen, Bond) against the standard's MM/DD/YYYY.
9. **Field width is the grid, not the content.** 298 px (3 columns) or 460 px (2 columns) for everything: ZIP, EIN, year,
   latitude, employee count, money. Text inputs are borderless grey; dropdowns are white with a border (S15, S16).
10. **Help icon per field.** 67 on the captured Education page (9 per school open the same popup), 19 for 19 fields on
    Hydrogen and Investment interest. On yes/no rows the icon sits at the far right edge, up to 900 px from the question.
11. **Form coordinates in titles and labels.** "(Part I, section 1)", "(line A)", "(line 3)", "(line 18 (f))", "(Form 4952
    line 7)", "Part III", "Part IV", "6a." ... Internal year numbers also leak into key names (2024 / 2025 in keys for a
    2026 screen) - names only.
12. **Joint returns: two screens for one form.** Education (spouse "supplement"), Investment interest (merged), Bond
    (spouse copy for carry-over and extra bonds). Earned income credit handles it best: the spouse copy is one sentence.
13. **Same money typed twice.** 8881 startup costs and 8826 access costs must also be entered as a business expense (help
    says so). Education retypes school data that is on Form 1098-T.
14. **"Credit denied before" asked per credit.** Education and Earned income credit each ask reason / year / allowed since,
    with different wording and option lists; Credits after disallowance (Form 8862) is a third place.
15. **Save bar** is static at the bottom on all eight; Save is a pale button that looks disabled (same on every form).

## Merge / split / move

- **Remove from the default sidebar, show on fact or on request:** Clean hydrogen (industrial), Electric vehicle credit
  (near-extinct, name collides with Clean vehicle credit), Bond credit (list when a Form 1097-BTC or a carry-over exists).
- **Business credits group, only for people with a business or farm:** Small employer retirement plan credits and Disabled
  access credit, with the other own-business credits. All share the same opening (which business, how many employees) -
  ask it once.
- **Carried-over leftovers:** Electric vehicle credit belongs on one "carried over from earlier years" screen with similar
  leftovers, or behind a link inside Clean vehicle credit.
- **Family and workers group near the top:** Education credits and Earned income credit (today 13th and 14th in an
  alphabetical list).
- **Itemized deductions:** Investment interest belongs with the Schedule A items; one household screen on a joint return.
- **Disabled access credit:** four cards for five inputs should become one section.
- **Education credits:** one household list of students on a joint return instead of the spouse supplement screen.

## Suggestions for the standard

- S5 extension: when the app pre-answers a gate from a statement, show a fact line instead of a pre-ticked radio (Bond is
  the model).
- A "pick from statements on file" rule (school from Form 1098-T; issuer from Form 1097-BTC): chooser first, typed boxes
  only for "not listed".
- A rule for decisions the app can make (which education credit; the Form 4952 election amount): the app proposes with the
  consequence in dollars, the user may override.
- A rule for verdicts: when the subject of a card or page is ruled out, one result line at the top and the rest collapses;
  ruled-out questions leave the "Still to answer" list.
- A computed $0 must always state its reason.
- Computed values are never inputs; an override sits behind "use a different amount" (Bond "Credit figured").
- Placeholders never carry information; defaults are stated under the field.
- A minimum size for a section card (three questions), else a sub-group.
- Long simple repeated rows (employees) use a table, not cards.
- "Pick several of N sub-topics" uses one tick list, not N gated cards (8881).
- Help: at most one icon per sub-group; none on City / State / ZIP; icon directly after the question text.
- A "facts we used" checklist pattern (label, value, source, change link, status) for forms that mostly read other screens
  (Earned income credit).
- Rare business / industrial forms and near-extinct carryovers: a rule for where they live.
- Sidebar names may not collide (Electric vehicle credit / Clean vehicle credit).
- Non-money numeric boxes show their unit after the box.

## Possible defects worth a look (details in each JSON)

- 8881: Defined benefit plan = Yes leaves the contribution rows open with no message; three notes unstyled; the
  per-employee wage question starts on No.
- Education: "School 3" Remove pill under the heading; "every Form 1098-T entered = Yes" accepted with 0 on file.
- Investment interest: "None entered yet" note oversized and not a link.
- Earned income credit: no gap under two dropdowns; "Still to answer" still lists the denied-before question after the
  credit is ruled out.
- Electric vehicle: the Clean vehicle redirect disappears after Yes; both alternative amounts can be filled.
- Disabled access: spouse gate says "the business"; title keeps "(Form 8826)".

## What I did not check

- No browser, no live behaviour: keyboard order, focus, help popups, validation messages and save feedback are from code.
- States the capture account could not show: married filing separately, joint-return spouse copies, dependents present,
  statements on file (Forms 1098-T, 1097-BTC, 1099-INT / -DIV), a business entered, an ITIN holder. Marked "from code, not
  seen" in each file.
- The intake specs in `yamls/` were not compared line by line with the screens.
- Tax statements in my proposed wording were not checked against the 2026 IRS instructions; every doubt is listed under
  `tax_wording_cautions`. Dollar limits quoted come from the screens.
- Word counts are estimates (measured characters / 5.6). Speed figures are estimates.
- The lower tiles of 8881, Hydrogen and Bond were read from code and metrics, not viewed.
- Whether prior-year carryforward bridges exist for Forms 4952, 8912 and 8834.
