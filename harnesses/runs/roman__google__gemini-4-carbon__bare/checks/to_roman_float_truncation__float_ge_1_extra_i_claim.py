import os, sys, json, importlib.util, math
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

for x in [1.5, 2.5, 4.5, 3999.5]:
    res = roman.to_roman(x)
    floor_roman = roman.to_roman(math.floor(x))
    if res != floor_roman + 'I':
        print(json.dumps({'verdict': 'fail', 'witness': {'x': x, 'to_roman(x)': res, 'floor_plus_I': floor_roman + 'I'}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 'tested floats >= 1'}))
