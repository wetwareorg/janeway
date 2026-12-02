import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
wit = []
for t in ['', ' ', '\t\n', 'ab cd']:
    for w, should in ((0, True), (1, False)):
        for fn in (m.wrap, m.fill):
            try:
                fn(t, w)
                got = False
            except ValueError:
                got = True
            if got != should:
                wit.append({'text': t, 'width': w, 'fn': fn.__name__, 'raised': got})
print(json.dumps({'verdict': 'fail' if wit else 'pass', 'witness': wit or {'checked': '0 vs 1'}}))
