import os, sys, json, random, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

rng = random.Random(2024)
input_words = set()

for width in [1, 2, 3, 5, 8]:
    for _ in range(500):
        words = ['a' * rng.randint(1, width + 5) for _ in range(rng.randint(1, 20))]
        text = ' '.join(words)
        orig_words = set(text.split())
        lines = mod.wrap(text, width)
        for line in lines:
            exceeds = len(line) > width
            # Check NL: single word from text whose length exceeds width
            # Check FOL: len(x2) > x1 <-> (~contains_space(x2) & len(x2) > x1)
            has_space = (' ' in line) or (len(line.split()) != 1)
            if exceeds:
                if has_space or (line not in orig_words):
                    print(json.dumps({'verdict': 'fail', 'witness': {'text': text, 'width': width, 'line': line}}))
                    sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'trials': 2500}}))
