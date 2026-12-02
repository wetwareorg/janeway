import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(999)
cases = ['', '   ', 'a', 'a b', 'hello\nworld', 'x'*100]
for _ in range(1000):
    cases.append(''.join(rng.choice('abcde \n\t') for _ in range(rng.randint(0, 80))))

for text in cases:
    for width in [1, 2, 5, 10, 80]:
        f = mod.fill(text, width)
        w = '\n'.join(mod.wrap(text, width))
        if f != w:
            print(json.dumps({'verdict': 'fail', 'witness': {'text': repr(text), 'width': width, 'fill': f, 'joined': w}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases)}}))
