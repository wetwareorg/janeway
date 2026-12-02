import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

allowed = set('IVXLCDM')
for n in range(1, 4000):
    s = roman.to_roman(n)
    if not isinstance(s, str) or len(s) < 1 or not set(s).issubset(allowed) or s != s.upper():
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'out': s}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'all 3999 outputs valid'}))
