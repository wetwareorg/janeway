import json, os, importlib.util
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
res1 = m.from_roman('mcmxciv')
res2 = m.from_roman('MCMXCIV')
if res1 == res2:
    print(json.dumps({'verdict': 'pass', 'witness': res1}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': (res1, res2)}))