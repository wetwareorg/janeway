import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

for x in [1e-323, 1e-10, 0.5, 0.9999999999999999]:
    res = roman.to_roman(x)
    if res != '':
        print(json.dumps({'verdict': 'fail', 'witness': {'x': x, 'res': res}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'floats in (0,1) returned empty string'}))
