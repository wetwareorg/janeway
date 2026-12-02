import importlib.util, os, json, random
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(1)
bad = None
for _ in range(40):
    toks = [rng.choice(['a', 'bb', 'ccc', 'dddd', 'e']) for _ in range(rng.randint(1, 20))]
    s = ' '.join(toks)
    w = rng.randint(1, 6)
    for line in m.wrap(s, w):
        if ' ' in line and len(line) > w:
            bad = {'s': s, 'w': w, 'line': line}
            break
    if bad:
        break
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'note': 'no spaced line exceeded width'}}))
