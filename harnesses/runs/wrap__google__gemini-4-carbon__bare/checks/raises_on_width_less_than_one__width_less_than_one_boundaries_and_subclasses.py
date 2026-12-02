import os, sys, json, importlib.util

src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_dir, 'wrap.py'))
if spec is None or spec.loader is None:
    raise RuntimeError('Cannot load wrap.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class WeirdInt(int):
    pass

texts = ['', 'hello', 'a b c', '   ']
widths = [0, -1, -2, -10**100, False, WeirdInt(0), WeirdInt(-5)]

for t in texts:
    for w in widths:
        for fn_name, fn in [('wrap', mod.wrap), ('fill', mod.fill)]:
            try:
                res = fn(t, w)
                print(json.dumps({'verdict': 'fail', 'witness': {'fn': fn_name, 'text': t, 'width': repr(w), 'returned': res}}))
                sys.exit(0)
            except ValueError:
                pass
            except Exception as e:
                print(json.dumps({'verdict': 'fail', 'witness': {'fn': fn_name, 'text': t, 'width': repr(w), 'exception': type(e).__name__}}))
                sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_widths': len(widths), 'tested_texts': len(texts)}}))
