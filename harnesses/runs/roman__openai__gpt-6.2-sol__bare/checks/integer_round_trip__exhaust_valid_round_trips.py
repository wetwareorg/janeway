import importlib.util, json, os
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
for n in range(1, 4000):
    encoded = None
    try:
        encoded = m.to_roman(n)
        got = m.from_roman(encoded)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'encoded': repr(encoded)[:100], 'exception': type(e).__name__}}))
        break
    if got != n:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'encoded': repr(encoded)[:100], 'actual': repr(got)[:100]}}))
        break
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'exhaustive_range': [1, 3999]}}))