import importlib.util, os, json
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
s, w = 'aa bb cc', 5
lines = m.wrap(s, w)
ok = lines == ['aa bb', 'cc']
if ok and len(lines) >= 2:
    fw = lines[1].split()[0]
    ok = len(lines[0]) + 1 + len(fw) > w
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'lines': lines, 'width': w}}))
