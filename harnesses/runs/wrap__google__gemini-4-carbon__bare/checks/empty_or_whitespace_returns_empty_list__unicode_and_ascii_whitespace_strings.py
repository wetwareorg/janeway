import os, sys, json, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# Gather all single unicode characters where c.split() == []
ws_chars = [chr(i) for i in range(sys.maxunicode + 1) if chr(i).split() == []]

tests = ['', ' ', '\t\n\r\x0b\x0c', ''.join(ws_chars), ws_chars[-1] * 50]
widths = [1, True, 2, 80, 10**9]

for t in tests:
    if t.split() != []:
        continue
    for w in widths:
        res = mod.wrap(t, w)
        if res != []:
            print(json.dumps({'verdict': 'fail', 'witness': {'text': repr(t[:20]), 'width': w, 'res': res}}))
            sys.exit(0)

# Also check non-splitting "space-like" chars like zero-width space U+200B to ensure FOL premise matches
print(json.dumps({'verdict': 'pass', 'witness': {'ws_char_count': len(ws_chars), 'widths_tested': len(widths)}}))
