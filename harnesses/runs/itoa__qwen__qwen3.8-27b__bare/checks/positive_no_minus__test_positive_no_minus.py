import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test8'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
for base in [2, 10, 16, 36]:
    for n in [1, 2, 100, 1000, 2147483647]:
        r = subprocess.run([binary, str(base), str(n)], capture_output=True, text=True)
        out = r.stdout.strip()
        if out.startswith('-'):
            print(json.dumps({"verdict": "fail", "witness": f"base={base}, n={n}, got '{out}'"}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": "positive numbers in bases 2,10,16,36 never start with '-'"}))