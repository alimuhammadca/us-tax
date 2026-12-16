"""Resolve diff3 conflict hunks that are comma-separated token lists (import lists).
usage: python tokmerge.py <file>   (file must have diff3 markers: <<<<<<< ||||||| ======= >>>>>>>)
Each hunk: result = ours - (base - theirs), plus (theirs - base) inserted after their predecessor.
Hunks are tokenised on commas over the whole hunk text, keeping line structure of ours.
Prints hunks it could not resolve (left as-is).
"""
import re, sys
p = sys.argv[1]
raw = open(p, 'rb').read().decode('utf-8')
nl = '\r\n' if '\r\n' in raw else '\n'
s = raw.replace('\r\n', '\n')
pat = re.compile(r'<<<<<<< [^\n]*\n(.*?)\|\|\|\|\|\|\| [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)

def toks(t):
    return [x.strip() for x in re.split(r'[,\n]', t) if x.strip()]

def merge(m):
    ours, base, theirs = m.group(1), m.group(2), m.group(3)
    o, b, t = toks(ours), toks(base), toks(theirs)
    removed = set(b) - set(t)
    added = [x for x in t if x not in b and x not in o]
    res = ours
    for r in removed:
        if r in o:
            new = re.sub(r'(?<![\w$])' + re.escape(r) + r', ?', '', res, count=1)
            if new == res:
                new = re.sub(r', ?' + re.escape(r) + r'(?![\w$])', '', res, count=1)
            res = new
    for x in added:
        i = t.index(x)
        prev = next((t[j] for j in range(i - 1, -1, -1) if t[j] in o or t[j] in res), None)
        if prev is None:
            print('UNRESOLVED (no predecessor) for', x); return m.group(0)
        new = re.sub(r'(?<![\w$])' + re.escape(prev) + r'(?![\w$]),?', lambda mm: prev + ', ' + x + (',' if mm.group(0).endswith(',') else ''), res, count=1)
        if new == res:
            print('UNRESOLVED insert', x); return m.group(0)
        res = new
    return res

s2 = pat.sub(merge, s)
open(p, 'wb').write(s2.replace('\n', nl).encode('utf-8'))
print('remaining markers:', s2.count('<<<<<<<'))
