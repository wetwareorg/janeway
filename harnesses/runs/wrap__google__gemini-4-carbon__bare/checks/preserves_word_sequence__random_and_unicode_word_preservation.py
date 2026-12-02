import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(42)
alphabet = ['a', 'b', ' ', '\n', '\r', '\t', '\u00a0', '\u2000', '\u200b', '\u0085', '\u2028', '\u2029', '\ud800', '\x00']

for i in range(2000):
    length = rng.randint(0, 100)
    text = ''.join(rng.choice(alphabet) for _ in range(length))
    width = rng.choice([1, 2, 3, 5, 10, 50, 1000])
    out = mod.fill(text, width)
    if out.split() != text.split():
        print(json.dumps({'verdict': 'fail', 'witness': {'text': repr(text), 'width': width, 'out': repr(out)}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'trials': 2000}}))
