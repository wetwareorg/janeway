import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

def trunc_div2(s):
    return int(s / 2) if s >= 0 else -((-s) // 2)

pairs = [
    (1073741824, 1073741824),
    (2000000000, 2000000000),
    (2147483647, 2147483647),
    (-1073741825, -1073741825),
    (-2000000000, -2000000000),
    (-2147483648, 2147483647),
    (2147483647, -2147483648),
]

for x0, x1 in pairs:
    res_ab = subprocess.run(['./median'], input=f'{x0} {x1}\n'.encode(), capture_output=True)
    res_ba = subprocess.run(['./median'], input=f'{x1} {x0}\n'.encode(), capture_output=True)
    expected = f'{trunc_div2(x0 + x1)}\n'.encode()
    if res_ab.stdout != expected or res_ba.stdout != expected or res_ab.stdout != res_ba.stdout:
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'x0': x0,
                'x1': x1,
                'stdout_x0_x1': res_ab.stdout.decode('latin1'),
                'stdout_x1_x0': res_ba.stdout.decode('latin1'),
                'expected_math': expected.decode()
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested_pairs': len(pairs)}}))
