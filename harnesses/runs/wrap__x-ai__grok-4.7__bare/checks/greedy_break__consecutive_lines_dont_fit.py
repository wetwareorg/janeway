import importlib.util, os, json, random
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(2)
bad = None
tried = 0
for n in range(2, 18):
    toks = [rng.choice(['a', 'bb', 'ccc', 'ddddd', 'z', 'ww']) for _ in range(n)]
    s = '  '.join(toks)
    for w in range(1, 10):
        lines = m.wrap(s, w)
        tried += 1
        for i in range(len(lines) - 1):
            fw = lines[i+1].split()[0]
            if len(lines[i]) + 1 + len(fw) <= w:
                bad = {'s': s, 'w': w, 'prev': lines[i], 'next': lines[i+1]}
                break
        if bad:
            break
    if bad:
        break
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'tried': tried}}))
