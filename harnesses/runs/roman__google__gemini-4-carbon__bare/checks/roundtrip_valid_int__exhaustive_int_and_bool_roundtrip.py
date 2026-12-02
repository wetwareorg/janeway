import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

for n in list(range(1, 4000)) + [True]:
    r = roman.to_roman(n)
    back = roman.from_roman(r)
    if back != n:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'roman': r, 'back': back}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'tested 1..3999 and True'}))
