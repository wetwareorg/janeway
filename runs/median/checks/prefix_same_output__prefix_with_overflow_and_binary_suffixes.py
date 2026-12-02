import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

# Note: a 40-digit number IS consumed by scanf("%d") with return value 1 (undefined/clamped), NOT stopped at!
# Test non-%d suffixes where scanf stops returning 1:
prefixes = [
    b'10 20 30',
    b'-50 100',
    b'42',
]
suffixes = [
    b'.99999 1000 2000',
    b'x 1000 2000',
    b' - 1000 2000',
    b' + 1000 2000',
    b' \x00 1000 2000',
    b' \xff\xfe 1000 2000',
    b',' + b'9' * 10000,
]

for pref in prefixes:
    r_pref = subprocess.run(['./median'], input=pref, capture_output=True)
    if r_pref.returncode != 0:
        raise RuntimeError('prefix failed unexpectedly')
    for suf in suffixes:
        full = pref + suf
        r_full = subprocess.run(['./median'], input=full, capture_output=True)
        if r_full.stdout != r_pref.stdout or r_full.returncode != 0:
            print(json.dumps({
                'verdict': 'fail',
                'witness': {
                    'prefix': pref.decode('latin1'),
                    'suffix_sample': suf[:30].decode('latin1'),
                    'full_stdout': r_full.stdout.decode('latin1'),
                    'pref_stdout': r_pref.stdout.decode('latin1')
                }
            }))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'prefixes': len(prefixes), 'suffixes': len(suffixes)}}))
