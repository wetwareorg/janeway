import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
texts = ['', '   ', 'a', 'a b', '  hello   world  ', 'x\n\ny\tz', '\u00a0q\u00a0']
bad = []
for s in texts:
    for w in (1, 2, 5, 40):
        for line in m.wrap(s, w):
            if line == '' or line[:1].isspace() or line[-1:].isspace():
                bad.append({'s': repr(s), 'w': w, 'line': repr(line)})
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'texts': len(texts)}}))
