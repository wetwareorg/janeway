import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
samples = ['', ' ', '   ', '\n', '\t\r\n', '\u00a0', '\u2003\u3000', '\x0b\f']
bad = []
for t in samples:
    assert t.split() == []
    for w in (1, 2, 8, 70):
        wr, fi = m.wrap(t, w), m.fill(t, w)
        if wr != [] or fi != '':
            bad.append({'text': repr(t), 'width': w, 'wrap': wr, 'fill': fi})
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad[:3] or {'n': len(samples)}}))
