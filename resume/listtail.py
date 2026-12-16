"""Resolve diff3 hunks where both sides appended items to the end of a comma list (one item / comment per line).
result = ours (comma added to its last item line) + the lines theirs added after the base's last line."""
import re, sys
p = sys.argv[1]
raw = open(p, 'rb').read().decode('utf-8'); nl = '\r\n' if '\r\n' in raw else '\n'; s = raw.replace('\r\n', '\n')
pat = re.compile(r'<<<<<<< [^\n]*\n(.*?)\|\|\|\|\|\|\| [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n', re.S)
def fix(m):
    ours, base, theirs = m.group(1), m.group(2), m.group(3)
    bl = base.rstrip('\n').split('\n'); tl = theirs.rstrip('\n').split('\n'); ol = ours.rstrip('\n').split('\n')
    n = len(bl)
    # theirs starts with the base lines (last one gained a comma)
    assert [x.rstrip(',') for x in tl[:n]] == [x.rstrip(',') for x in bl], 'theirs does not extend base'
    assert [x.rstrip(',') for x in ol[:n]] == [x.rstrip(',') for x in bl], 'ours does not extend base'
    added = tl[n:]
    last = ol[-1]
    if not last.rstrip().endswith(','): ol[-1] = last.rstrip() + ','
    return '\n'.join(ol + added) + '\n'
s2 = pat.sub(fix, s)
assert '<<<<<<<' not in s2
open(p, 'wb').write(s2.replace('\n', nl).encode('utf-8'))
print('ok')
