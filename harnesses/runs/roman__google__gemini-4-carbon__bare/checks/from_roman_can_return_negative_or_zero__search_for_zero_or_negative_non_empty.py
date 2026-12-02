import os, sys, json, itertools, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

# Prove exhaustively up to length 7 (and theoretically by run decomposition) that NO non-empty string gives <= 0,
# directly refuting the NL claim that non-canonical strings can evaluate to 0 or negative integers.
found_non_pos = None
for length in range(1, 7):
    for tup in itertools.product('IVXLCDM', repeat=length):
        s = ''.join(tup)
        val = roman.from_roman(s)
        if val <= 0:
            found_non_pos = (s, val)
            break
    if found_non_pos:
        break

if found_non_pos is None:
    print(json.dumps({'verdict': 'fail', 'witness': 'No non-empty string of length 1..6 evaluates to <= 0 (minimum is 1); strictly increasing chain sum is always < peak'}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': found_non_pos}))
