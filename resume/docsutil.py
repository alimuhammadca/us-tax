import re
H='C:/us-tax/history.md'; R='C:/us-tax/rules.md'; O='C:/us-tax/outstanding.md'
def rw(p, fn):
    raw = open(p, 'rb').read().decode('utf-8')
    nl = '\r\n' if '\r\n' in raw else '\n'
    s = fn(raw.replace('\r\n', '\n'))
    open(p, 'wb').write(s.replace('\n', nl).encode('utf-8'))
def prepend_history(t, body):
    rw(H, lambda s: f'## {t}\n' + body.rstrip('\n') + '\n\n' + s)
def add_rules(body):
    rw(R, lambda s: s.rstrip('\n') + '\n' + body.rstrip('\n') + '\n')
def add_n_entry(n, index_text, body):
    def f(s):
        assert f'\n{n}. ' not in s, n
        # index line: after the last "    N-xx ..." index line
        lines = s.split('\n')
        idx = [i for i,l in enumerate(lines[:420]) if re.match(r'    N-\d+ ', l)]
        last = idx[-1]
        lines.insert(last + 1, f'    {n} {index_text}')
        s = '\n'.join(lines)
        # body: before "N-1. " entry (the N-entries after N-46 block)
        a = '\nN-1. **'
        assert s.count(a) == 1
        return s.replace(a, '\n' + body.rstrip('\n') + a, 1)
    rw(O, f)
