import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

for count in [1, 2, 15, 16, 17, 32, 33, 1025]:
    nums = ' '.join(str((i * 123457) % 2000000000 - 1000000000) for i in range(count))
    for suffix in ['', ' garbage!@#', '.999', '\x00\xff']:
        inp = nums.encode('ascii') + suffix.encode('latin1')
        res = subprocess.run(['./median'], input=inp, capture_output=True)
        if res.returncode != 0 or res.stderr != b'':
            print(json.dumps({'verdict': 'fail', 'witness': {'count': count, 'suffix': suffix, 'stderr': res.stderr.decode('latin1')}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_counts': [1, 2, 15, 16, 17, 32, 33, 1025]}}))
