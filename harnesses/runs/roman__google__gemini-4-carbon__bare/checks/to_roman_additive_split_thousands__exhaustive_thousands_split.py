import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

for n in range(1001, 4000):
    lhs = roman.to_roman(n)
    rhs = 'M' + roman.to_roman(n - 1000)
    if lhs != rhs:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'lhs': lhs, 'rhs': rhs}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'all n in 1001..3999 matched'}))
