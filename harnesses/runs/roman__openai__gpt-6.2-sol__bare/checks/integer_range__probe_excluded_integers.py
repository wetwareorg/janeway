import importlib.util, json, os, random
from pathlib import Path
p = Path(os.environ['JANEWAY_SRC']) / 'roman.py'
s = importlib.util.spec_from_file_location('roman', p)
m = importlib.util.module_from_spec(s)
s.loader.exec_module(m)
r = random.Random(81)
inputs = list(range(-32, 1)) + list(range(4000, 4033)) + [-2**8192, 2**8192] + [r.choice((-1, 1)) * (4000 + r.getrandbits(128)) for _ in range(250)]
for n in inputs:
    label = n if n.bit_length() < 64 else {'bits': n.bit_length(), 'sign': 1 if n > 0 else -1, 'low_hex': hex(abs(n) & 0xffff)}
    try:
        result = m.to_roman(n)
    except ValueError:
        continue
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': label, 'exception': type(e).__name__}}))
        break
    else:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': label, 'returned': repr(result)[:100]}}))
        break
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'inputs_tested': len(inputs), 'max_bits': 8193}}))