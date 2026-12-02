import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

# Pairs of (full_input, expected_int_prefix_input)
cases = [
    (b'1.5', b'1'),
    (b'1.5 100 200', b'1'),
    (b'0x10 100 200', b'0'),
    (b'10 - 20 30', b'10'),
    (b'10 + 20 30', b'10'),
    (b'10 --20 30', b'10'),
    (b'5e3 100 200', b'5'),
    (b'7\x00 100 200', b'7'),
    (b'- 10 20', b''),
    (b'+ 10 20', b''),
]

for full_inp, pref_inp in cases:
    r_full = subprocess.run(['./median'], input=full_inp, capture_output=True)
    r_pref = subprocess.run(['./median'], input=pref_inp, capture_output=True)
    if r_full.stdout != r_pref.stdout or r_full.returncode != r_pref.returncode or r_full.stderr != r_pref.stderr:
        print(json.dumps({
            'verdict': 'fail',
            'witness': {
                'full': full_inp.decode('latin1'),
                'prefix': pref_inp.decode('latin1'),
                'full_out': r_full.stdout.decode('latin1'),
                'pref_out': r_pref.stdout.decode('latin1'),
                'full_rc': r_full.returncode,
                'pref_rc': r_pref.returncode
            }
        }))
        raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'cases': len(cases)}}))
