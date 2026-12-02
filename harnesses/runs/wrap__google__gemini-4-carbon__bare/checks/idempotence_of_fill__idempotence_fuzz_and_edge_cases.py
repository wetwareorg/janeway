import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(555)
cases = ['', ' ', '\n\n', 'a', 'abcdef', 'a bb ccc dddd eeeee']
for _ in range(1500):
    cases.append(''.join(rng.choice(['x', 'y', ' ', '\n', '\t', '\u2000']) for _ in range(rng.randint(0, 100))))

for text in cases:
    for width in [1, 2, 3, 5, 10, 40]:
        once = mod.fill(text, width)
        twice = mod.fill(once, width)
        if twice != once:
            print(json.dumps({'verdict': 'fail', 'witness': {'text': repr(text), 'width': width, 'once': repr(once), 'twice': repr(twice)}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases), 'widths': 6}}))
