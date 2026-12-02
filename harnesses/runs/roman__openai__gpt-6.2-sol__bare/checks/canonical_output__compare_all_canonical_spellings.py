import importlib.util, json, os
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
th = ('', 'M', 'MM', 'MMM')
h = ('', 'C', 'CC', 'CCC', 'CD', 'D', 'DC', 'DCC', 'DCCC', 'CM')
t = ('', 'X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC')
u = ('', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX')
for n in range(1, 4000):
    expected = th[n//1000] + h[n//100%10] + t[n//10%10] + u[n%10]
    try:
        got = m.to_roman(n)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'expected': expected, 'exception': type(e).__name__}}))
        break
    if got != expected:
        print(json.dumps({'verdict': 'fail', 'witness': {'n': n, 'expected': expected, 'actual': repr(got)[:100]}}))
        break
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'exhaustive_range': [1, 3999]}}))