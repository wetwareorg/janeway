import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(777)
for width in [1, 2, 3, 4, 5, 10, 17]:
    for _ in range(500):
        n_words = rng.randint(0, 30)
        words = ['x' * rng.randint(1, width) for _ in range(n_words)]
        text = ' '.join(words)
        lines = mod.wrap(text, width)
        for line in lines:
            if len(line) > width:
                print(json.dumps({'verdict': 'fail', 'witness': {'text': text, 'width': width, 'line': line}}))
                sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'widths_tested': 7, 'trials_per_width': 500}}))
