import json, os, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
res = m.from_roman('IIII')
if res == 4:
    print(json.dumps({'verdict': 'pass', 'witness': res}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': res}))