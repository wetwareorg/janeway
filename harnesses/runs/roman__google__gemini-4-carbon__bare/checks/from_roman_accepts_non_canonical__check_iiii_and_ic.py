import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

a = roman.from_roman('IIII')
b = roman.from_roman('IC')
if a != 4 or b != 99:
    print(json.dumps({'verdict': 'fail', 'witness': {'IIII': a, 'IC': b}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'IIII': a, 'IC': b}}))
