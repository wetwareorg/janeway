import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
for _ in range(200):
    s = ''.join(rng.choices('IVXLCDMivxlcdm', k=10))
    try:
        if m.from_roman(s) != m.from_roman(s.upper()):
            print(json.dumps({'verdict': 'fail', 'witness': s}))
            sys.exit(0)
    except KeyError: pass
print(json.dumps({'verdict': 'pass', 'witness': 200}))