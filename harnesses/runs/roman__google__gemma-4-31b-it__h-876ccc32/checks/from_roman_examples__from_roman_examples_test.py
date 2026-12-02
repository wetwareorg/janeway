import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
examples = {'MCMXCIV': 1994, 'IV': 4, 'IX': 9}
for s, expected in examples.items():
    if m.from_roman(s) != expected:
        print(json.dumps({'verdict': 'fail', 'witness': s}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 3}))