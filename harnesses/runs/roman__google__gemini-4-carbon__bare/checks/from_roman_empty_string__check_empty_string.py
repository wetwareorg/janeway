import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

res = roman.from_roman('')
if res != 0 or type(res) is not int:
    print(json.dumps({'verdict': 'fail', 'witness': repr(res)}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': res}))
