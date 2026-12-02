import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
examples = {1994: 'MCMXCIV', 1: 'I', 3999: 'MMMCMXCIX'}
for x, expected in examples.items():
    if m.to_roman(x) != expected:
        print(json.dumps({'verdict': 'fail', 'witness': x}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 3}))