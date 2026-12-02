import importlib.util, json, os
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
w = {'parser_input': 'MMMM', 'encoder_input': 4000}
try:
    got = m.from_roman('MMMM')
except Exception as e:
    w['parser_exception'] = type(e).__name__
    parser_ok = False
else:
    w['parser_return'] = repr(got)[:100]
    parser_ok = got == 4000
try:
    got = m.to_roman(4000)
except Exception as e:
    w['encoder_exception'] = type(e).__name__
    encoder_ok = isinstance(e, ValueError)
else:
    w['encoder_return'] = repr(got)[:100]
    encoder_ok = False
print(json.dumps({'verdict': 'pass' if parser_ok and encoder_ok else 'fail', 'witness': w}))