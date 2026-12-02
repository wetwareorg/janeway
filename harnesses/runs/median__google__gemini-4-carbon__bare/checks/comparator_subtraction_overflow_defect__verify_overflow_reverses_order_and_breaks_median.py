import os, subprocess, json

src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'median.c')
if not os.path.isfile(c_file):
    raise FileNotFoundError(c_file)

subprocess.run(['gcc', '-O2', '-o', 'median', c_file], check=True)

candidates = [
    [-2000000000, 2000000000, 0],
    [2000000000, -2000000000, 0],
    [0, 2000000000, -2000000000],
    [-2000000000, 0, 2000000000],
    [2000000000, 0, -2000000000],
    [0, -2000000000, 2000000000],
    [-2147483648, 2147483647, 100],
    [2147483647, -2147483648, 100],
    [100, 2147483647, -2147483648],
]

broken_median = None
for arr in candidates:
    true_med = sorted(arr)[len(arr) // 2]
    p = subprocess.run(['./median'], input=' '.join(map(str, arr)).encode(), capture_output=True)
    if p.returncode == 0 and p.stdout.strip():
        got = int(p.stdout.strip())
        if got != true_med:
            broken_median = {'input': arr, 'true_median': true_med, 'got': got}
            break

if broken_median is not None:
    print(json.dumps({'verdict': 'pass', 'witness': broken_median}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': 'comparator overflow did not break median on any tested extreme input'}))
