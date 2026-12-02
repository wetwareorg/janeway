import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(123)
ws = [' ', '  ', '\t', '\n', '\r\n', '\u00a0', '\u1680', '\u3000', ' \t\n\u2028 ']
words_pool = ['a', 'bb', 'ccc', 'dddd', 'eeeee', '\u200b', 'x'*15]

for _ in range(1000):
    n = rng.randint(0, 25)
    words = [rng.choice(words_pool) for _ in range(n)]
    s1 = rng.choice(['', rng.choice(ws)]) + ''.join(w + rng.choice(ws) for w in words)
    s2 = ' '.join(words)
    assert s1.split() == s2.split()
    for width in [1, 2, 3, 5, 10, 20]:
        r1 = mod.wrap(s1, width)
        r2 = mod.wrap(s2, width)
        if r1 != r2:
            print(json.dumps({'verdict': 'fail', 'witness': {'s1': repr(s1), 's2': repr(s2), 'width': width, 'r1': r1, 'r2': r2}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'trials': 1000}}))
