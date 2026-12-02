import os, sys, json, random, unicodedata, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# Test every single unicode codepoint to see if any whitespace char survives split() as a word!
for cp in range(sys.maxunicode + 1):
    ch = chr(cp)
    if ch.isspace() or unicodedata.category(ch) in ('Zs', 'Zl', 'Zp'):
        lines = mod.wrap(f'a{ch}b', 10)
        for line in lines:
            if len(line) < 1 or ' '.join(line.split()) != line:
                print(json.dumps({'verdict': 'fail', 'witness': {'codepoint': hex(cp), 'lines': lines}}))
                sys.exit(0)
            # Also check NL claim: no non-space whitespace characters
            for c in line:
                if c != ' ' and c.isspace():
                    print(json.dumps({'verdict': 'fail', 'witness': {'codepoint': hex(cp), 'char_in_line': repr(c), 'lines': lines}}))
                    sys.exit(0)

rng = random.Random(31415)
for _ in range(1000):
    text = ''.join(rng.choice(['a', 'bb', ' ', '  ', '\t', '\n', '\u00a0']) for _ in range(30))
    for w in [1, 2, 5]:
        for line in mod.wrap(text, w):
            if len(line) < 1 or ' '.join(line.split()) != line or line.startswith(' ') or line.endswith(' ') or '  ' in line:
                print(json.dumps({'verdict': 'fail', 'witness': {'text': repr(text), 'width': w, 'line': repr(line)}}))
                sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'checked_all_unicode': sys.maxunicode + 1, 'random_trials': 1000}}))
