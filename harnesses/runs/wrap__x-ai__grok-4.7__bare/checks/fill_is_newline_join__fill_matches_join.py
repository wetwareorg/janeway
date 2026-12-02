import importlib.util, os, json, random
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(3)
bad = None
cases = ['', '   ', 'only', 'aa bb', 'one two three four', 'x\n\ny z']
for i in range(10):
    cases.append(' '.join(rng.choice(['a', 'bb', 'ccc']) for _ in range(i)))
for s in cases:
    for w in (1, 2, 4, 10):
        lines = m.wrap(s, w)
        filled = m.fill(s, w)
        joined = '\n'.join(lines)
        if filled != joined or (lines and (filled.endswith('\n') or filled.split('\n') != lines)):
            bad = {'s': s, 'w': w, 'fill': filled, 'join': joined, 'lines': lines}
            break
    if bad:
        break
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'cases': len(cases)}}))
