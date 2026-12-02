import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
bad = []
cases = [('  supercalifragilistic  ', 3), ('word', 4), ('word', 5), ('\n\tZ\n', 1), ('\u00a0only\u00a0', 2)]
for s, w in cases:
    tok = s.split()
    assert len(tok) == 1
    got = m.wrap(s, w)
    if got != [tok[0]]:
        bad.append({'s': s, 'w': w, 'got': got, 'tok': tok[0]})
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or cases[0]}))
