import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for x in [1, 2000, 3999]:
    res = subprocess.run([sys.executable, os.path.join(SRC, 'roman.py'), str(x)], capture_output=True, text=True)
    if res.stdout != m.to_roman(x) + '\n':
        print(json.dumps({'verdict': 'fail', 'witness': x}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': 3}))