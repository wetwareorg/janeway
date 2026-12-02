import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for x in range(1, 4000):
    if m.from_roman(m.to_roman(x)) != x:
        print(json.dumps({'verdict': 'fail', 'witness': x}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 3999}))