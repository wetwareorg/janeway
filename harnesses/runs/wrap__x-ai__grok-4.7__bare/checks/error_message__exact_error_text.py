import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
expected = 'width must be positive'
bad = []
for t in ['', 'hello', 'a b c']:
    for w in (-5, -1, 0):
        for fn in (m.wrap, m.fill):
            try:
                fn(t, w)
                bad.append({'text': t, 'width': w, 'fn': fn.__name__, 'raised': False})
            except Exception as e:
                msg = e.args[0] if e.args else None
                if type(e) is not ValueError or msg != expected or str(e) != expected:
                    bad.append({'text': t, 'width': w, 'fn': fn.__name__, 'type': type(e).__name__, 'msg': msg})
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad[:4] or {'msg': expected}}))
