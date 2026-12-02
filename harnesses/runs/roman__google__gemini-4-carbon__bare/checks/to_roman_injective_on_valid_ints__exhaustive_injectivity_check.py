import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

seen = {}
for n in range(1, 4000):
    s = roman.to_roman(n)
    if s in seen:
        print(json.dumps({'verdict': 'fail', 'witness': {'n1': seen[s], 'n2': n, 's': s}}))
        sys.exit(0)
    seen[s] = n
print(json.dumps({'verdict': 'pass', 'witness': len(seen)}))
