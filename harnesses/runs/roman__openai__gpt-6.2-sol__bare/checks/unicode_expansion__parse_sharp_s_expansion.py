import importlib.util, json, os
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
x = '\u00df'
w = {'input': x, 'uppercase': x.upper()}
try:
    got = m.from_roman(x)
except Exception as e:
    w['exception'] = type(e).__name__
    ok = isinstance(e, KeyError)
else:
    w['actual'] = repr(got)[:100]
    ok = False
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': w}))