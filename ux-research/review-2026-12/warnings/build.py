"""Builds the before/after page of warning rewrites from the drafted batches (out_A..out_D.json in the scratch folder
given as argv[1]) -> warnings.json and warning-rewrites.html in this folder."""
import json, sys, os, glob, statistics

SRC = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in sorted(glob.glob(os.path.join(SRC, 'out_*.json'))):
    for r in json.load(open(f, encoding='utf-8')):
        r['batch'] = os.path.basename(f)[4]
        for k in ('before', 'after', 'screen', 'what_changed', 'note', 'code', 'file', 'verdict'):
            r[k] = str(r.get(k) or '')
        r['verdict'] = r['verdict'].lower() if r['verdict'].lower() in ('rewrite', 'keep', 'unsure') else 'unsure'
        r['blocking'] = bool(r.get('blocking'))
        rows.append(r)
json.dump(rows, open(os.path.join(HERE, 'warnings.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
rw = [r for r in rows if r['verdict'] == 'rewrite']
stats = {
    'total': len(rows),
    'rewrite': len(rw),
    'keep': sum(1 for r in rows if r['verdict'] == 'keep'),
    'unsure': sum(1 for r in rows if r['verdict'] == 'unsure'),
    'blocking': sum(1 for r in rows if r['blocking']),
    'before_median': int(statistics.median(len(r['before']) for r in rw)) if rw else 0,
    'after_median': int(statistics.median(len(r['after']) for r in rw)) if rw else 0,
}
print(stats)
data = json.dumps([{k: r[k] for k in ('code', 'file', 'blocking', 'screen', 'before', 'after', 'verdict', 'what_changed', 'note')} for r in rows],
                  ensure_ascii=False).replace('</', '<\\/')
html = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
html = html.replace('__DATA__', data).replace('__STATS__', json.dumps(stats))
open(os.path.join(HERE, 'warning-rewrites.html'), 'w', encoding='utf-8', newline='\n').write(html)
print('written', len(html))
