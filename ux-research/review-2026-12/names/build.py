# Builds names.json (the before/after table of sidebar names) from data/lang_sidebar.csv and the proposals below.
import csv, json, re, io
rows = list(csv.DictReader(open('../data/lang_sidebar.csv', encoding='utf-8-sig')))

# Tax Return: form number -> short title (from the IRS form titles the previews already show, shortened)
T = {
 'Form 1040': 'Your income tax return', 'Form 1040-SR': 'Income tax return for seniors',
 'Form 1040-NR': 'Nonresident alien income tax return', 'Form 1040-SS': 'Self-employment tax return (U.S. territories)',
 'Schedule 1': 'Additional income and adjustments', 'Schedule 1-A': 'Additional deductions (tips, overtime, car loan, seniors)',
 'Schedule 2': 'Additional taxes', 'Schedule 3': 'Additional credits and payments', 'Schedule 3-A': 'Federal public benefit',
 'Schedule A': 'Itemized deductions', 'Schedule B': 'Interest and dividends', 'Schedule C': 'Business profit or loss',
 'Schedule D': 'Capital gains and losses', 'Schedule E': 'Rental, royalty and partnership income',
 'Schedule EIC': 'Earned income credit: qualifying children', 'Schedule F': 'Farm profit or loss',
 'Schedule H': 'Household employment taxes', 'Schedule J': 'Farm income averaging',
 'Schedule R': 'Credit for the elderly or disabled', 'Schedule SE': 'Self-employment tax', 'Schedule 8812': 'Credits for children and other dependents',
 'Schedule A (Form 8911)': 'Refueling property details', 'Schedule A (Form 4136)': 'Fuel credit by business activity',
 'Schedule A (Form 8936)': 'Clean vehicle credit amount', 'Schedule A (Form 1062)': 'Gain on the farmland sale',
 'Form 172': 'Net operating losses', 'Form 461': 'Limit on business losses', 'Form 982': 'Cancelled debt left out of income',
 'Form 1062': 'Tax deferral on a farmland sale', 'Form 1116': 'Foreign tax credit', 'Form 2106': 'Employee business expenses',
 'Form 2210': 'Underpayment of estimated tax', 'Form 2210-F': 'Underpayment of estimated tax (farmers and fishers)',
 'Form 2441': 'Child and dependent care expenses', 'Form 2555': 'Foreign earned income', 'Form 3800': 'General business credit',
 'Form 3903': 'Moving expenses', 'Form 4136': 'Fuel tax credit', 'Form 4137': 'Tax on unreported tips',
 'Form 4547': 'Trump account election', 'Form 4562': 'Depreciation', 'Form 4563': 'American Samoa income exclusion',
 'Form 4684': 'Casualties and thefts', 'Form 4797': 'Sales of business property', 'Form 4835': 'Farm rental income',
 'Form 4868': 'Extension of time to file', 'Form 4952': 'Investment interest deduction', 'Form 4972': 'Tax on lump-sum distributions',
 'Form 5074': 'Tax allocated to Guam or the Northern Mariana Islands', 'Form 5329': 'Additional taxes on retirement accounts',
 'Form 5695': 'Home energy credits', 'Form 6198': 'At-risk limits', 'Form 6251': 'Alternative minimum tax',
 'Form 6252': 'Installment sale income', 'Form 6765': 'Research credit', 'Form 6781': 'Section 1256 contracts and straddles',
 'Form 7206': 'Self-employed health insurance deduction', 'Form 7207': 'Advanced manufacturing production credit',
 'Form 7210': 'Clean hydrogen production credit', 'Form 8283': 'Noncash charitable gifts', 'Form 8379': 'Injured spouse allocation',
 'Form 8396': 'Mortgage interest credit', 'Form 8582': 'Passive activity loss limits', 'Form 8606': 'Nondeductible IRAs',
 'Form 8611': 'Low-income housing credit recapture', 'Form 8615': "Tax on a child's unearned income",
 'Form 8689': 'Tax allocated to the U.S. Virgin Islands', 'Form 8801': 'Credit for prior-year minimum tax',
 'Form 8814': "Child's interest and dividends on your return", 'Form 8815': 'Savings bond interest exclusion',
 'Form 8824': 'Like-kind exchanges', 'Form 8826': 'Disabled access credit', 'Form 8828': 'Mortgage subsidy recapture',
 'Form 8829': 'Home office expenses', 'Form 8833': 'Tax treaty position', 'Form 8834': 'Qualified electric vehicle credit',
 'Form 8839': 'Adoption expenses', 'Form 8844': 'Empowerment zone employment credit',
 'Form 8853': 'Archer MSAs and long-term care insurance', 'Form 8859': 'D.C. first-time homebuyer credit carryforward',
 'Form 8862': 'Claiming credits after disallowance', 'Form 8863': 'Education credits', 'Form 8880': 'Retirement savings credit',
 'Form 8881': 'Small employer retirement plan credits', 'Form 8888': 'Refund split between accounts',
 'Form 8889': 'Health savings accounts', 'Form 8911': 'Alternative fuel refueling property credit',
 'Form 8912': 'Tax credit bond credit', 'Form 8919': 'Uncollected Social Security and Medicare tax on wages',
 'Form 8933': 'Carbon oxide sequestration credit', 'Form 8938': 'Foreign financial assets',
 'Form 8941': 'Small employer health insurance credit', 'Form 8949': 'Sales of investments and other property',
 'Form 8958': 'Community property allocation', 'Form 8959': 'Additional Medicare tax', 'Form 8960': 'Net investment income tax',
 'Form 8962': 'Premium tax credit', 'Form 8990': 'Business interest expense limit',
 'Form 8995': 'Business income deduction (simplified)', 'Form 8995-A': 'Business income deduction',
}
TNOTE = {
 'Form 1040-SR': 'Blank template today; not listed in production.', 'Form 1040-NR': 'Blank template today; not listed in production.',
 'Form 1040-SS': 'Blank template today; not listed in production.',
 'Schedule 3-A': 'Title taken from the IRS draft the preview uses.',
 'Form 8862 statement': 'A statement attached to Form 8862, not a form.',
 'Form 4547': 'Official title, as printed on the form.',
}

# Other sections: before -> (after, verdict, why).  verdict: keep | rename | check (rename, wording to confirm against the screen)
P = {
 # Get started
 'Select statements': ('Your tax statements', 'rename', '"Statements" is the app\'s word; owner 2026-12-12: the word is Tax Statements (W-2, 1099).'),
 'Your checklist': (None, 'keep', ''),
 'Last year 1040': ("Last year's return", 'rename', 'Says what it is without the form number.'),
 'Prior-year carryovers': ('Amounts carried over from last year', 'rename', '"Carryovers" is tax jargon.'),
 'Select tax scenarios': ('What happened in 2026', 'rename', '"Scenarios" does not say what is being asked. The year follows the tax year.'),
 # Personal
 'Identification': ('About you', 'rename', 'Name, Social Security number and date of birth; "Identification" sounds like a document check.'),
 'Dependent': ('About <first name>', 'rename', "Uses the dependent's own name once it is entered; a dependent is not always a child, so no name says 'child' unless the IRS rule is limited to children."),
 'Address': ('Your address', 'rename', 'Small change, matches "About you".'),
 'Filing status': ('Marital and filing status', 'rename', 'Most people know their marital status, not the term "filing status".'),
 'Digital assets': ('Crypto and other digital assets', 'rename', 'Leads with the word people use.'),
 'Presidential election campaign': ('Election campaign fund ($3 choice)', 'rename', 'Says it is a small yes/no choice.'),
 'Third party designee': ('Someone who can talk to the IRS for you', 'rename', '"Designee" is IRS wording.'),
 'Own children': ("<first name>'s own children", 'rename', "On a dependent's tab it is unclear whose children are meant."),
 # Incomes
 'Employment': ('Jobs and wages (W-2)', 'rename', 'W-2 is a document most employees recognise.'),
 'Tips': ('Tips not counted in your W-2 pay', 'check', 'The screen is about tips the employer did not report; confirm it covers nothing else.'),
 'Medicaid waiver payments': ('Pay for caring for someone at home (Medicaid waiver)', 'rename', 'Leads with the situation, keeps the official term.'),
 'Uncollected Social Security': ('Paid as a contractor but really an employee', 'check', 'Describes who needs it (Form 8919); confirm the wording against the screen.'),
 'Combat pay': (None, 'keep', ''),
 'Child and dependent care': (None, 'keep', ''),
 'Adoption expenses': (None, 'keep', ''),
 'Other earned income': ('Other pay that counts as wages', 'rename', '"Earned income" is a tax term.'),
 'Interest income': (None, 'keep', ''),
 'Dividend income': (None, 'keep', ''),
 'IRA income': ('IRA withdrawals', 'rename', 'Money taken out of an IRA is not thought of as "income".'),
 'Pension withdrawals': ('Pensions, 401(k) and annuities', 'rename', 'Names the accounts people have.'),
 'Social Security benefits': (None, 'keep', ''),
 'Capital gain/loss': ('Sales of investments and property', 'rename', '"Capital gain/loss" is the result, not what the user did.'),
 'Installment sales (Form 6252)': ('Sales paid over several years', 'rename', 'Plain description; the form number moves to the small line.'),
 'Other incomes': ('Other income', 'rename', 'Grammar.'),
 'Rental & royalty income': ('Rental property and royalties', 'rename', 'Small change.'),
 'Business income (Schedule C)': ('Self-employment and business', 'rename', 'Freelancers do not think of themselves as a "business".'),
 'Farm income (Schedule F)': ('Farm income', 'rename', 'Form number moves to the small line.'),
 'Farm income averaging (Schedule J)': ('Spreading farm income over three years', 'rename', 'Says what the choice does.'),
 'Farm rental (Form 4835)': ('Farmland rented for a share of the crop', 'rename', 'Tells it apart from ordinary rental income.'),
 'Self-employment tax options': ('Self-employment tax: special cases', 'check', 'Ministers, church employees and the optional methods; confirm the full scope of the screen.'),
 'Depreciable assets (Form 4562)': ('Equipment, vehicles and buildings (depreciation)', 'rename', 'Leads with the things, keeps the term.'),
 'Business property sales (Form 4797)': ('Sale of business or rental property', 'rename', 'Form number moves to the small line.'),
 'Like-kind exchanges (Form 8824)': ('Property swaps (like-kind exchange)', 'rename', 'Leads with the plain word, keeps the term.'),
 'Business casualties and thefts (Form 4684)': ('Damaged or stolen business property', 'rename', '"Casualties" is IRS wording.'),
 'Income adjustments': ('IRA, student loan and other deductions from income', 'check', 'Names the common items; confirm the list against the screen.'),
 'HSA (Form 8889)': ('Health savings account (HSA)', 'rename', 'Spells out the abbreviation.'),
 'Archer MSA / LTC (Form 8853)': ('Medical savings accounts and long-term care insurance', 'rename', 'Spells out two abbreviations.'),
 'Foreign income': ('Income earned while living abroad', 'check', 'The screen is the foreign earned income exclusion; confirm it is not used for other foreign income.'),
 'Income earned in a US territory': (None, 'keep', ''),
 'Tax treaty positions (Form 8833)': ('Tax treaty claims', 'rename', '"Positions" is legal wording.'),
 'Lump-sum distributions': ('Lump-sum retirement payout (born before 1936)', 'rename', 'Says who it can apply to.'),
 'Other tax items': ('Other taxes (rare cases)', 'rename', '"Items" says nothing; "rare" tells most people to skip it.'),
 'Low-income housing credit recapture (Form 8611)': ('Low-income housing credit to pay back', 'rename', '"Recapture" is jargon.'),
 'Mortgage subsidy recapture (Form 8828)': ('Mortgage subsidy to pay back (home sold)', 'rename', '"Recapture" is jargon.'),
 'Household employees (Schedule H)': ('Nanny and other household employees', 'rename', 'Leads with the common case.'),
 'Kiddie income': ("Tax on <first name>'s investment income", 'rename', '"Kiddie" is slang for a tax rule.'),
 "Child's int. & dividends": ("A child's interest and dividends on your return", 'rename', 'No abbreviation. Stays "child": the IRS allows this choice only to a parent, for a child (Form 8814).'),
 # Deductions
 'Additional deductions (Schedule 1-A)': ('Tips, overtime, car loan interest and senior deduction', 'check', 'Names the four deductions; confirm all four are on the screen.'),
 'Noncash charity (Form 8283)': ('Items given to charity (not cash)', 'rename', 'Plain wording.'),
 'Business interest limit (Form 8990)': ('Limit on business loan interest', 'rename', 'Small change; form number moves to the small line.'),
 'Self-employed health insurance and retirement plans': (None, 'keep', ''),
 'Home office (Form 8829)': ('Home office', 'rename', 'Form number moves to the small line.'),
 'Education credits (Form 8863)': ('College tuition credits', 'rename', 'Says what triggers it.'),
 'Home energy credits (Form 5695)': ('Home energy credits', 'rename', 'Form number moves to the small line.'),
 'Homebuyer credit repayment (Form 5405)': ('First-time homebuyer credit to pay back', 'rename', 'Says which credit.'),
 'Suspended passive losses (Form 8582)': ('Losses from a business you own part of but do not run', 'check', '"Suspended passive losses" is the hardest name in the list; confirm the plain wording.'),
 'General business credit (Form 3800)': ('Business credits (combined and carried over)', 'rename', 'Says what the form does.'),
 'Credit for the elderly or disabled (Schedule R)': ('Credit for age 65 or older, or disabled', 'rename', 'States the age.'),
 'Investment interest (Form 4952)': ('Interest on money borrowed to invest', 'rename', 'Could be read as interest earned.'),
 'Prior-year minimum tax credit (Form 8801)': ('Credit for minimum tax paid in an earlier year', 'rename', 'Word order a non-expert can follow.'),
 'Clean vehicle credit (Form 8936)': ('Electric and clean vehicle credit', 'rename', 'Leads with "electric".'),
 'Alternative fuel vehicle refueling credit (Form 8911)': ('EV charger and fuelling equipment credit', 'rename', 'The common case is a home charger.'),
 'Credit for tax credit bonds (Form 8912)': ('Credit from tax credit bonds', 'rename', 'Small change.'),
 'Electric vehicle credit (Form 8834)': ('Older electric vehicle credit (carried over)', 'rename', 'Tells it apart from the current vehicle credit.'),
 'Fuel tax credit (Form 4136)': ('Fuel tax credit (farm and off-road use)', 'rename', 'Says who it is for.'),
 'Clean hydrogen production credit (Form 7210)': ('Clean hydrogen production credit', 'rename', 'Form number moves to the small line.'),
 'Carbon oxide sequestration credit (Form 8933)': ('Carbon capture credit', 'rename', 'The everyday term.'),
 'Advanced manufacturing production credit (Form 7207)': ('Advanced manufacturing production credit', 'rename', 'Form number moves to the small line.'),
 'Small employer retirement plan credits (Form 8881)': ('Credits for starting an employee retirement plan', 'rename', 'Says what earns the credit.'),
 'Credit for increasing research activities (Form 6765)': ('Research credit', 'rename', 'Shorter.'),
 'Disabled access credit (Form 8826)': ('Credit for making a business accessible', 'rename', 'Says what earns the credit.'),
 'Empowerment zone employment credit (Form 8844)': ('Empowerment zone employment credit', 'rename', 'Form number moves to the small line.'),
 'Small employer health insurance credit (Form 8941)': ('Credit for employee health insurance (small employer)', 'rename', 'Says what earns the credit.'),
 'Mortgage interest credit (Form 8396)': ('Mortgage credit certificate credit', 'rename', 'Not the mortgage interest deduction; needs a certificate.'),
 'District of Columbia homebuyer credit (Form 8859)': ('D.C. first-time homebuyer credit (carried over)', 'rename', 'Only a carryover remains.'),
 'Premium tax credit (Form 8962)': ('Marketplace health insurance (premium tax credit)', 'rename', 'Leads with what the user bought.'),
 'Qualified business income deduction': ('Business income deduction (20%)', 'rename', '"Qualified business income" is jargon.'),
 'Standard or itemized deductions': (None, 'keep', ''),
 'Foreign tax credit (Form 1116)': ('Tax paid to other countries', 'rename', 'Says what the user did.'),
 'Retirement savings credit (Form 8880)': ('Retirement savings credit', 'rename', 'Form number moves to the small line.'),
 'Earned income credit': (None, 'keep', ''),
 # Applications
 'Missing or wrong W-2 or 1099-R (Form 4852)': ('My W-2 or 1099-R is missing or wrong', 'rename', "In the user's own voice."),
 'Extension of time': ('More time to file (extension)', 'rename', 'Says what it gives.'),
 'Estimated tax payments': (None, 'keep', ''),
 'Credits after disallowance': ('Claiming a credit the IRS denied before', 'rename', '"Disallowance" is IRS wording.'),
 'Other payments / credits': ('Other payments and refundable credits', 'rename', 'Small change.'),
 'Injured spouse (Form 8379)': ('Protect your share of a joint refund (injured spouse)', 'rename', '"Injured spouse" sounds medical.'),
 'Foreign assets (Form 8938)': ('Foreign accounts and investments', 'rename', 'Plain wording.'),
 'Child Tax Credit settings': ('Child Tax Credit questions', 'rename', '"Settings" sounds like app preferences.'),
 'Refund and amount owed': ('Your refund or amount you owe', 'rename', 'Small change.'),
}

# Owner 2026-12-12: the spouse's tab speaks about the spouse (to the Family Head). A Personal screen whose name says "you"
# has its own name on the spouse's ids (the '-spouse' form ids of the row); gen.py writes it for those ids.
SPOUSE_TAB = {'Identification': 'About your spouse', 'Address': "Your spouse's address",
              'Third party designee': 'Someone who can talk to the IRS for your spouse'}

def form_ref(label):
    m = re.search(r'\((Form [0-9A-Z-]+|Schedule [0-9A-Z-]+)\)\s*$', label)
    return m.group(1) if m else ''

out = []
missing = []
for r in rows:
    sec, before = r['section'], r['label']
    if sec == 'Tax Return':
        m = re.match(r'^(.*?)(\s*\((Family Head|Spouse|\{…\})\))?$', before)
        base, who = m.group(1).strip(), (m.group(2) or '').strip()
        if base == 'Form 8862 statement':
            after, why = 'Form 8862 statement · Explanation attached to Form 8862', 'title'
        else:
            t = T.get(base)
            if not t: missing.append(before); continue
            after = f'{base} · {t}' + (f' {who}' if who else '')
        who_note = "The copy's income category shows in brackets, as today." if who == '({…})' else ''
        out.append({'section': sec, 'before': before, 'after': after, 'verdict': 'title', 'form': '',
                    'why': ' '.join(x for x in [TNOTE.get(base, ''), who_note] if x)})
    else:
        p = P.get(before)
        if not p: missing.append(before); continue
        after, verdict, why = p
        out.append({'section': sec, 'before': before, 'after': after or before,
                    **({'after_spouse': SPOUSE_TAB[before]} if before in SPOUSE_TAB else {}),
                    'verdict': verdict, 'form': form_ref(before), 'why': why})
assert not missing, missing
order = ['Get started', 'Personal', 'Incomes', 'Deductions', 'Applications', 'Tax Return']
out.sort(key=lambda o: order.index(o['section']))
json.dump(out, open('names.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
import collections
print(len(out), collections.Counter(o['verdict'] for o in out), collections.Counter(o['section'] for o in out))
print('longest after:', max(len(o['after']) for o in out), max((o['after'] for o in out), key=len))
