import importlib.util, os, json, random
p = os.path.join(os.environ['JANEWAY_SRC'], 'wrap.py')
spec = importlib.util.spec_from_file_location('wrapmod', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rng = random.Random(0)
words_pool = ['a', 'bb', 'ccc', 'toolongword', 'x', 'Hello', 'cafe\u0301', '\u4e16\u754c', 'a-b', '1']
bad = None
tried = 0
for n in range(0, 15):
    for w in (1, 2, 3, 5, 8, 12):
        toks = [rng.choice(words_pool) for _ in range(n)]
        gaps = [rng.choice([' ', '  ', '\n', '\t', ' \n ']) for _ in range(max(n-1, 0))]
        s = toks[0] if n else ''
        for i, g in enumerate(gaps):
            s += g + toks[i+1]
        if n == 0:
            s = rng.choice(['', '  ', '\n\t'])
        got = ' '.join(m.wrap(s, w))
        exp = ' '.join(s.split())
        tried += 1
        if got != exp:
            bad = {'s': s, 'w': w, 'got': got, 'exp': exp}
            break
    if bad:
        break
print(json.dumps({'verdict': 'fail' if bad else 'pass', 'witness': bad or {'tried': tried}}))
