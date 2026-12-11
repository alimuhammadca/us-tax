"""Build the per-form markdown files and the data for the shareable page from forms/json/*.json."""
import json, glob, os, re, collections, io

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
os.makedirs(os.path.join(SITE, 'data'), exist_ok=True)
os.makedirs(os.path.join(ROOT, 'md'), exist_ok=True)

DIMS = ['layout', 'language', 'sections', 'flow', 'speed', 'relevance', 'consistency']
SECTION_ORDER = ['Get started', 'Personal', 'Incomes', 'Deductions', 'Applications', 'Dependent tab']


def s(v):
    if v is None:
        return ''
    if isinstance(v, (list, tuple)):
        return '; '.join(s(x) for x in v)
    if isinstance(v, dict):
        return '; '.join(f'{k}: {s(x)}' for k, x in v.items())
    return str(v)


def slug(tab, form_id):
    base = re.sub(r'[^a-z0-9]+', '-', form_id.lower()).strip('-')
    return ('d-' if tab == 'dependent' else 'f-') + base


def lst(v):
    if v is None or v == '':
        return []
    return v if isinstance(v, list) else [v]


def num(v):
    try:
        return int(round(float(v)))
    except Exception:
        return 0


def md_form(d):
    o = io.StringIO()
    w = lambda *a: o.write(' '.join(a) + '\n')
    w(f"# {s(d.get('sidebar_label'))}")
    w()
    w(f"- Tab: {s(d.get('tab'))} | Section: {s(d.get('sidebar_section'))} | Form id: `{s(d.get('form_id'))}`")
    w(f"- Component: `{s(d.get('component_file'))}`")
    sc = d.get('spouse_copy') or {}
    if isinstance(sc, dict) and sc.get('exists'):
        w(f"- Spouse copy: `{s(sc.get('form_id'))}` - {s(sc.get('differences'))}")
    w(f"- Purpose: {s(d.get('purpose_plain'))}")
    w(f"- Who needs it: {s(d.get('who_needs_it'))}")
    pn = d.get('proposed_name') or {}
    if isinstance(pn, dict):
        w(f"- Proposed name: **{s(pn.get('sidebar'))}** - {s(pn.get('one_line_purpose'))}")
    w(f"- Placement: {s(d.get('placement'))}")
    w()
    w('## Scores (1 poor - 5 good)')
    w()
    w('| Area | Score | Why |')
    w('|---|---|---|')
    scs = d.get('scores') or {}
    rs = d.get('score_reasons') or {}
    for k in DIMS:
        w(f"| {k} | {s(scs.get(k))} | {s(rs.get(k)).replace('|', '/')} |")
    w()
    t = d.get('today') or {}
    w('## Today')
    w()
    w(s(t.get('summary')))
    w()
    if lst(t.get('sections')):
        w('| Section | Opens when | Questions | Remark |')
        w('|---|---|---|---|')
        for x in lst(t.get('sections')):
            if isinstance(x, dict):
                w(f"| {s(x.get('title')).replace('|','/')} | {s(x.get('gate')).replace('|','/')} | {s(x.get('questions'))} | {s(x.get('remark')).replace('|','/')} |")
        w()
    c = t.get('counts') or {}
    if c:
        w('Counts: ' + ', '.join(f"{k.replace('_', ' ')} {s(v)}" for k, v in c.items()))
        w()
    w('## Findings')
    w()
    for f in lst(d.get('findings')):
        if not isinstance(f, dict):
            continue
        w(f"- **[{s(f.get('severity'))} / {s(f.get('area'))} / effort {s(f.get('effort'))}]** {s(f.get('issue'))}")
        w(f"  - Evidence: {s(f.get('evidence'))}")
        w(f"  - Recommendation: {s(f.get('recommendation'))}" + (f" ({s(f.get('standard'))})" if s(f.get('standard')) else ''))
    w()
    w('## Proposed form')
    w()
    for st in lst(d.get('proposed_structure')):
        if not isinstance(st, dict):
            continue
        w(f"{s(st.get('step'))}. **{s(st.get('section'))}** - shown when: {s(st.get('shown_when'))}")
        for q in lst(st.get('questions')):
            w(f"   - {s(q)}")
        if s(st.get('notes')):
            w(f"   - _{s(st.get('notes'))}_")
    w()

    def table(title, key, cols):
        rows = [r for r in lst(d.get(key)) if isinstance(r, dict)]
        if not rows:
            return
        w(f'## {title}')
        w()
        w('| ' + ' | '.join(h for h, _ in cols) + ' |')
        w('|' + '---|' * len(cols))
        for r in rows:
            w('| ' + ' | '.join(s(r.get(k)).replace('|', '/').replace('\n', ' ') for _, k in cols) + ' |')
        w()

    table('Label rewrites', 'label_rewrites', [('Current', 'current'), ('Proposed', 'proposed'), ('Why', 'why')])
    table('Notes and help', 'note_help_rewrites', [('Current', 'current'), ('Action', 'action'), ('Proposed', 'proposed')])
    table('Hide when not relevant', 'hide_rules', [('What', 'what'), ('Hide when', 'hide_when'), ('The app already knows from', 'fact_source')])
    table('Ask once', 'ask_once', [('Question', 'question'), ('Also asked on', 'also_asked_on'), ('Should live on', 'recommended_owner')])
    table('Fill in for the user', 'prefill', [('Field', 'field'), ('From', 'from'), ('How shown', 'how_shown')])
    sp = d.get('speed') or {}
    if isinstance(sp, dict) and sp:
        w('## Input speed')
        w()
        for k in ['typical_user', 'today', 'after', 'biggest_saving']:
            w(f"- {k.replace('_', ' ').capitalize()}: {s(sp.get(k))}")
        w()

    def bullets(title, key):
        rows = [s(x) for x in lst(d.get(key)) if s(x)]
        if rows:
            w(f'## {title}')
            w()
            for r in rows:
                w(f'- {r}')
            w()

    bullets('Quick wins', 'quick_wins')
    bullets('Bigger changes', 'bigger_changes')
    bullets('Questions for the owner', 'open_questions_for_owner')
    bullets('Possible defects', 'possible_defects')
    bullets('Suggestions for the standard', 'standard_suggestions')
    bullets('Tax wording to verify', 'tax_wording_cautions')
    bullets('Not checked', 'not_checked')
    return o.getvalue()


def main():
    index = []
    problems = []
    area_counts = collections.Counter()
    sev_counts = collections.Counter()
    totals = collections.Counter()
    for path in sorted(glob.glob(os.path.join(ROOT, 'json', '*.json'))):
        try:
            d = json.load(open(path, encoding='utf-8'))
        except Exception as e:
            problems.append(f'{os.path.basename(path)}: {e}')
            continue
        tab = s(d.get('tab')) or ('dependent' if os.path.basename(path).startswith('dependent') else 'taxpayer')
        fid = s(d.get('form_id')) or os.path.basename(path)[:-5].split('__', 1)[-1]
        key = slug(tab, fid)
        scs = d.get('scores') or {}
        scores = {k: max(0, min(5, num(scs.get(k)))) for k in DIMS}
        section = s(d.get('sidebar_section')) or 'Other'
        if tab == 'dependent':
            section = 'Dependent tab'
        elif section.lower().replace('-', ' ') == 'get started':
            section = 'Get started'
        fnd = [f for f in lst(d.get('findings')) if isinstance(f, dict)]
        for f in fnd:
            area_counts[s(f.get('area')).lower()] += 1
            sev_counts[s(f.get('severity')).capitalize()] += 1
        for k in ['label_rewrites', 'hide_rules', 'ask_once', 'prefill', 'possible_defects', 'open_questions_for_owner', 'note_help_rewrites']:
            totals[k] += len(lst(d.get(k)))
        pn = d.get('proposed_name') if isinstance(d.get('proposed_name'), dict) else {}
        c = (d.get('today') or {}).get('counts') or {}
        index.append({
            'key': key, 'tab': tab, 'form_id': fid, 'section': section,
            'label': s(d.get('sidebar_label')), 'proposed': s(pn.get('sidebar')),
            'purpose': s(d.get('purpose_plain')), 'who': s(d.get('who_needs_it')),
            'scores': scores, 'total': sum(scores.values()),
            'findings': len(fnd), 'high': sum(1 for f in fnd if s(f.get('severity')).lower() == 'high'),
            'height': num(c.get('height_expanded_px')), 'questions': num(c.get('questions_all_open')),
            'placement': s(d.get('placement')),
        })
        json.dump(d, open(os.path.join(SITE, 'data', key + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        open(os.path.join(ROOT, 'md', os.path.basename(path)[:-5] + '.md'), 'w', encoding='utf-8', newline='\n').write(md_form(d))
    index.sort(key=lambda r: (SECTION_ORDER.index(r['section']) if r['section'] in SECTION_ORDER else 99, r['label'].lower()))
    summary = {}
    sp = os.path.join(ROOT, 'summary.json')
    if os.path.exists(sp):
        summary = json.load(open(sp, encoding='utf-8'))
    standard = open(os.path.join(ROOT, '_standard.md'), encoding='utf-8').read()
    out = {'forms': index, 'areas': dict(area_counts), 'severities': dict(sev_counts), 'totals': dict(totals),
           'summary': summary, 'standard': standard, 'dims': DIMS, 'sections': SECTION_ORDER}
    json.dump(out, open(os.path.join(SITE, 'data', 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(len(index), 'forms;', sum(r['findings'] for r in index), 'findings;', dict(sev_counts))
    print('totals', dict(totals))
    for p in problems:
        print('PROBLEM', p)
    keys = [r['key'] for r in index]
    dup = [k for k, n in collections.Counter(keys).items() if n > 1]
    if dup:
        print('DUPLICATE KEYS', dup)


if __name__ == '__main__':
    main()
