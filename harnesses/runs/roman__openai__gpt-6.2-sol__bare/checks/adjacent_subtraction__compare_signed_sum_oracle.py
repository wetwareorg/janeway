import importlib.util, itertools, json, os, random
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
a = 'IVXLCDMivxlcdm'
v = dict(zip(a, [1, 5, 10, 50, 100, 500, 1000] * 2))
r = random.Random(91)
short = (''.join(x) for n in range(5) for x in itertools.product(a, repeat=n))
long = (''.join(r.choices(a, k=n)) for n in [r.randrange(5, 400) for _ in range(350)] + [65536])
count = 0
for x in itertools.chain(['iVxLcDm', 'MIXC', 'IIV', 'iVxLcDm' * 10000, 'm' * 100000], short, long):
    count += 1
    nums = [v[c] for c in x]
    expected = sum(nums) - 2 * sum(left for left, right in zip(nums, nums[1:]) if left < right)
    try:
        got = m.from_roman(x)
    except Exception as e:
        got = {'exception': type(e).__name__}
    if got != expected:
        w = {'length': len(x), 'input_prefix': x[:64], 'case_index': count, 'seed': 91, 'expected': expected, 'actual': repr(got)[:100]}
        print(json.dumps({'verdict': 'fail', 'witness': w}))
        break
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'inputs_tested': count, 'max_length': 100000}}))