import sys, re
sys.path.insert(0, sys.argv[1])
from docsutil import *
T = sys.argv[2]; BE = sys.argv[3]; UI = sys.argv[4]; NN = 'N-81'
prepend_history(T, f"""Second review round, builder rve (V791; be {BE}, ui {UI}): each PFIC fund card on Other taxes (rare cases) shows its worked-out
1291TAX, saved as the output column out_form_1040.tac_form8621_fund_taxes_json - worked-out figures, not an answer (N-73 Q5); Forms 1099-MISC
rents / royalties above the properties give an advisory notice that links to Rental property and royalties (N-75 A14); the SE optional
methods are worked out both ways before the choice - "Show both results" under each optional-method question, POST
/api/tax-return/se-optional-method-choices, per the 2026 Instructions for Schedule SE ("Figure the EIC, ACTC, and child and dependent care
credit with and without using the optional methods") (N-76); the CRP question only with a K-1 (Form 1065) box 20 code AQ (N-76); the
reduced-exclusion reason on a swapped home (new saved field pf_like_kind_exchange_item.home_reduced_exclusion_reason), sharing the Sale of
your home rule (N-80 (1)); the passive general business credit rows still not allowed carry an owner across a joint -> separate change
(N-80 (4)). Merge: guard tests, FlagWordsGuardTest, the full backend and UI suites and the listed e2e specs run at the merge (the builder
had not run them). Open questions in {NN}.""")
add_rules("""- The reduced section 121 maximum has one implementation: HomeSaleFollowUps.reducedMaximum / reasonQualifies (Sale of your home and
  swapped homes). Form 3800 carryforward rows carry an `owner`; bridge-seeded rows carry `carriedIn` and never count as typed.
- An output (worked-out) column on out_form_1040 is not a saved answer: tac_form8621_fund_taxes_json holds each PFIC fund's line 16e
  (1291TAX) for the read-only note on its card, matched by card index AND name.
""")
add_n_entry(NN, 'Second review round, builder rve (PFIC fund 1291TAX, 1099-MISC rents notice, SE optional methods both ways, CRP AQ, swapped-home reduced exclusion, passive GBC owners; V791): what waits (2026-12-16).',
f"""{NN}. **Second review round, builder rve - what waits** (history {T}; V791). Built closest to the IRS text - morning review.
  Q1 N-80 (1): the days since the earlier excluded sale are not asked on the swap (no field beyond the one approved), so after a Yes to the
     earlier sale the reduced limit is not shortened by them (Sale of your home does the same with its date blank); a notice tells the user
     to lower the amount. Rec: add a date field if the owner wants it exact. Example: earlier sale 181 days before - the true limit is
     61,986, the app allows up to 250,000.
  Q3 N-75 A14: the Forms 1099-MISC rents / royalties notice is on the checklist (linked to Rental property and royalties), not on that
     screen itself. Rec: show it on the screen too, later (UI only).
  Q4 N-76 CRP / AQ: any partnership K-1 with box 20 code AQ shows the CRP question, whoever the K-1 belongs to. Rec: filter by owner
     (recipient TIN), like StatementRecipientMatch.
  Accepted at the merge (coordinator): Q2 - the output column out_form_1040.tac_form8621_fund_taxes_json (worked-out figures, not an answer).
  Gap: Form8611Carry adds "taken" passive rows without an owner.
""")
B = 'BUILT ' + T[:10] + ' (rve, ' + NN + '): '
marks = [('N-73. **', '  4. Open: show each PFIC fund'), ('N-73. **', '  5. **1291TAX per fund on screen**'),
         ('N-76. **', '  - Show the SE tax and the EIC both ways'), ('N-76. **', '  - CRP question shown whenever'),
         ('N-80. **', '  (1) N-68 (e): BUILT'), ('N-80. **', '  (4) N-67 (15):')]
def fix(s):
    for start, anchor in marks:
        i = s.index('\n' + start); j = s.find('\nN-', i + 5)
        region = s[i:j]
        assert region.count(anchor) == 1, anchor
        pre = re.match(r'(\s*(?:\(\w+\)|\d+\.|-|Not built:)\s*)', anchor).group(1)
        s = s[:i] + region.replace(anchor, pre + B + anchor[len(pre):], 1) + s[j:]
    a = 'Not built: A14 (Form 1099-MISC box 1 / 2 above the rents / royalties typed - advisory), '
    assert s.count(a) == 1
    s = s.replace(a, 'A14 ' + B + 'Form 1099-MISC box 1 / 2 above the rents / royalties typed - advisory. Not built: ', 1)
    return s
rw(O, fix)
print('ok')
