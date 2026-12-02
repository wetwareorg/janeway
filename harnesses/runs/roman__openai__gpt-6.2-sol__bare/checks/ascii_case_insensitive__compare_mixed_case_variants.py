import importlib.util, itertools, json, os, random
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
a = 'IVXLCDMivxlcdm'
r = random.Random(822)
short = (''.join(x) for n in range(5) for x in itertools.product(a, repeat=n))
long = (''.join(r.choices(a, k=n)) for n in [r.randrange(5, 500) for _ in range(500)] + [10000, 100000])
def compare(x):
    try:
        v = m.from_roman(x)
    except Exception as e:
        return {'exception': type(e).__name__}
    return {'value': v}
count = 0
for x in itertools.chain(short, long):
    count += 1
    before, after = compare(x), compare(x.upper())
    if 'exception' in before or 'exception' in after or before != after:
        w = {'length': len(x), 'input_prefix': x[:64], 'original': repr(before)[:100], 'upper': repr(after)[:100], 'case_index': count, 'seed': 822}
        print(json.dumps({'verdict': 'fail', 'witness': w}))
        break
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'inputs_tested': count, 'max_length': 100000}}))