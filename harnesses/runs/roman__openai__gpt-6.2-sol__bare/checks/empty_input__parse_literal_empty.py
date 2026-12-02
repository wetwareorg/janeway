import importlib.util, json, os
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
w = {'input': ''}
try:
    got = m.from_roman('')
except Exception as e:
    w['exception'] = type(e).__name__
    ok = False
else:
    w['actual'] = repr(got)[:100]
    ok = got == 0
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))