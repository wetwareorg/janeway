import os, sys, subprocess, importlib.util, json
src_dir = os.environ['JANEWAY_SRC']
rle_path = os.path.join(src_dir, 'rle.py')
spec = importlib.util.spec_from_file_location('rle', rle_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

test_cases = [
    ('encode', 'aaab'),
    ('encode', '\r'),
    ('encode', '\r\r\n'),
    ('decode', '3\r'),
    ('decode', '2a1\r'),
    ('other', '2x'),
    ('', '2x'),
    ('--help', '2x'),
]

failed = None
for mode, x1 in test_cases:
    expected = rle.encode(x1) if mode == 'encode' else rle.decode(x1)
    proc = subprocess.run(
        [sys.executable, rle_path, mode],
        input=x1.encode('utf-8'),
        capture_output=True,
    )
    if proc.returncode != 0:
        failed = {'mode': mode, 'x1': x1, 'returncode': proc.returncode, 'stderr': proc.stderr.decode('utf-8', 'replace')[:100]}
        break
    got = proc.stdout.decode('utf-8')
    if got != expected:
        failed = {'mode': mode, 'x1': x1, 'expected': expected, 'got': got}
        break

if failed:
    print(json.dumps({'verdict': 'fail', 'witness': failed}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(test_cases)}}))
