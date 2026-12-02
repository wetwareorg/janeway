import os, subprocess, json

src = os.path.join(os.environ['JANEWAY_SRC'], 'median.c')
assert os.path.isfile(src)
subprocess.run(['gcc', '-std=c17', '-O0', '-g', src, '-o', './median'], check=True)

# Helper for scanf("%d") failure on suffix alone
with open('./sc.c', 'w') as f:
    f.write('#include <stdio.h>\nint main(void){int v; return scanf("%d", &v)==1 ? 0 : 1;}\n')
subprocess.run(['gcc', '-std=c17', '-O0', './sc.c', '-o', './sc'], check=True)

def scan_fails(s):
    return subprocess.run(['./sc'], input=s.encode(), capture_output=True).returncode != 0

prefixes = ['', '0', '1', '1 2 3', '-5 10', '42 ']
suffixes = ['abc', ' abc', '.5 9', ' + ', ' - ', '+abc', '; 100', 'x10', ',99']

for pfx in prefixes:
    for sfx in suffixes:
        assert scan_fails(sfx), f'expected scan_fails on {sfx!r}'
        comb = pfx + sfx
        r_pfx = subprocess.run(['./median'], input=pfx.encode(), capture_output=True, timeout=2)
        r_comb = subprocess.run(['./median'], input=comb.encode(), capture_output=True, timeout=2)
        if r_pfx.stdout != r_comb.stdout or r_pfx.returncode != r_comb.returncode:
            print(json.dumps({'verdict': 'fail', 'witness': {'prefix': pfx, 'suffix': sfx, 'pfx_out': r_pfx.stdout.decode(), 'comb_out': r_comb.stdout.decode(), 'pfx_rc': r_pfx.returncode, 'comb_rc': r_comb.returncode}}))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'pairs': len(prefixes)*len(suffixes)}}))
