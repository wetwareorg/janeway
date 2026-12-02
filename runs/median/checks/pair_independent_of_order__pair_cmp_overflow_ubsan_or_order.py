import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-ftrapv', '-o', 'median_trapv', c_file], check=True)

pairs = [
    (-2147483648, 1),
    (1, -2147483648),
    (2147483647, -2),
    (-2, 2147483647),
]

for x0, x1 in pairs:
    res = subprocess.run(['./median_trapv'], input=f'{x0} {x1}\n'.encode(), capture_output=True)
    if res.returncode != 0:
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'x0': x0,
                'x1': x1,
                'returncode_with_ftrapv': res.returncode,
                'reason': 'signed integer overflow in cmp or addition'
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': pairs}}))
