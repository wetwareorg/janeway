import json, os, random, subprocess, sys, importlib.util, pathlib
SRC = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('m', os.path.join(SRC, 'roman.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
if m.from_roman('IIII') != 4:
    print(json.dumps({'verdict': 'fail', 'witness': 'IIII'}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': 'IIII'}))