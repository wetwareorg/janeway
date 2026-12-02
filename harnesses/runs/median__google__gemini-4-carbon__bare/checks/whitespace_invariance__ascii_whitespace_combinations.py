import os, subprocess, json, random

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

rng = random.Random(777)
ws_chars = [' ', '\t', '\n', '\r', '\f', '\v']

token_lists = [
    [],
    ['42'],
    ['-10', '0', '+25', '100', '-5'],
    ['10', '20', 'stop_here', '9999'],
    ['bad_start', '1', '2']
]

for toks in token_lists:
    canonical = ' '.join(toks).encode('ascii')
    p_ref = subprocess.run(['./median'], input=canonical, capture_output=True)
    assert p_ref.returncode in (0, 1) and (p_ref.stdout or p_ref.stderr)
    for _ in range(15):
        parts = [''.join(rng.choice(ws_chars) for _ in range(rng.randint(0, 20)))]
        for i, t in enumerate(toks):
            parts.append(t)
            sep_len = rng.randint(1, 20) if i + 1 < len(toks) else rng.randint(0, 20)
            parts.append(''.join(rng.choice(ws_chars) for _ in range(sep_len)))
        variant = ''.join(parts).encode('ascii')
        p = subprocess.run(['./median'], input=variant, capture_output=True)
        if (p.stdout, p.stderr, p.returncode) != (p_ref.stdout, p_ref.stderr, p_ref.returncode):
            print(json.dumps({
                'verdict': 'fail',
                'witness': {
                    'canonical': repr(canonical),
                    'variant': repr(variant),
                    'ref': (p_ref.stdout.decode(), p_ref.stderr.decode(), p_ref.returncode),
                    'got': (p.stdout.decode(), p.stderr.decode(), p.returncode)
                }
            }))
            raise SystemExit(0)

print(json.dumps({'verdict': 'pass', 'witness': 'tested ASCII whitespace permutations across 5 token sequences'}))
