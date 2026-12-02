import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
results = []
for base in range(2, 37):
    r = subprocess.run([binary, str(base), '0'], capture_output=True, text=True)
    out = r.stdout.strip()
    results.append((base, out))
    if out != '0':
        print(json.dumps({"verdict": "fail", "witness": f"base={base}, got '{out}'"}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": "all 35 bases produce '0'"}))