import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

# Token 1: '100', Token 2: '200', Token 3: '3.5' (not an integer token!), Token 4: '999'
# If scanning stops at the first token that is not an integer ('3.5'),
# only [100, 200] should be used -> median 150.
# Instead, scanf('%d') consumes '3' out of '3.5', using [100, 200, 3] -> median 100!
inp = '100 200 3.5 999\n'
p_with_junk = subprocess.run(['./median'], input=inp.encode(), capture_output=True, timeout=5)
p_prefix = subprocess.run(['./median'], input=b'100 200\n', capture_output=True, timeout=5)

if p_with_junk.stdout != p_prefix.stdout or p_with_junk.returncode != p_prefix.returncode:
    print(json.dumps({
        'verdict': 'fail',
        'witness': {
            'input': inp,
            'got_stdout': p_with_junk.stdout.decode('latin1'),
            'prefix_only_stdout': p_prefix.stdout.decode('latin1')
        }
    }))
    raise SystemExit(0)

# Also test overflow token: '99999999999999999999999' is not a C int, or '0x10'
print(json.dumps({'verdict': 'pass', 'witness': inp}))
