import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
texts = ['', 'a', 'hello world', '  x  y\n', 'longword']
widths = [-10**18, -2, -1, 0, False, 1, True, 2, 70, 10**6]
bad = []
for t in texts:
    for w in widths:
        for fn in (m.wrap, m.fill):
            raised = False
            try:
                fn(t, w)
            except ValueError:
                raised = True
            except Exception as e:
                bad.append((t, w, fn.__name__, type(e).__name__))
                continue
            if raised != (w < 1):
                bad.append((t, int(w) if isinstance(w, bool) else w, fn.__name__, raised))
if bad:
    print(json.dumps({'verdict': 'fail', 'witness': bad[:5]}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'widths': [-1, 0, 1, 2], 'texts': texts}}))
