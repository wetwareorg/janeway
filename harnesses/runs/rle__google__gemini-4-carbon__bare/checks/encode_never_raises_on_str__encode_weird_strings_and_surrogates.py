import os, sys, json, random, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

tests = [
    '',
    '\ud800',
    '\udfff' * 5,
    '\ud800\udfff',
    '{',
    '}',
    '{0}',
    '\x00',
    '\U0010ffff',
    '\ufffe\uffff',
]

rng = random.Random(2024)
for _ in range(500):
    s = ''.join(chr(rng.randint(0, 0x10FFFF)) for _ in range(rng.randint(0, 30)))
    tests.append(s)

for s in tests:
    try:
        res = rle.encode(s)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'ords': [ord(c) for c in s], 'error': repr(e)}}))
        sys.exit(0)
    if not isinstance(res, str):
        print(json.dumps({'verdict': 'fail', 'witness': {'ords': [ord(c) for c in s], 'type': str(type(res))}}))
        sys.exit(0)
    if (res == '') != (s == ''):
        print(json.dumps({'verdict': 'fail', 'witness': {'ords': [ord(c) for c in s], 'res': res}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(tests)}}))
