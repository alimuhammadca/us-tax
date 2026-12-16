# Resolve changelog-master conflicts: keep both, ordering <!-- comment --> + <include> groups by V number.
import re, sys
p = (sys.argv[1] if len(sys.argv) > 1 else r'C:/us-tax/us-tax-be') + '/src/main/resources/db/changelog/db.changelog-master.xml'
raw = open(p, 'rb').read().decode('utf-8'); nl = '\r\n' if '\r\n' in raw else '\n'; s = raw.replace('\r\n', '\n')
pat = re.compile(r'<<<<<<< [^\n]*\n(.*?)(?:\|\|\|\|\|\|\| [^\n]*\n.*?)?=======\n(.*?)>>>>>>> [^\n]*\n', re.S)
def groups(t):
    out, cur = [], []
    for line in t.splitlines(keepends=True):
        cur.append(line)
        if '<include ' in line:
            out.append(''.join(cur)); cur = []
    assert not ''.join(cur).strip(), cur
    return out
def vnum(g):
    return int(re.search(r'changes/V(\d+)__', g).group(1))
def fix(m):
    gs = groups(m.group(1)) + [g for g in groups(m.group(2)) if g not in m.group(1)]
    return ''.join(sorted(gs, key=vnum))
s2 = pat.sub(fix, s)
assert '<<<<<<<' not in s2
open(p, 'wb').write(s2.replace('\n', nl).encode('utf-8'))
print('ok')
