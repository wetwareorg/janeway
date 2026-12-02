import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test2'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
for base in range(2, 37):
    r = subprocess.run([binary, str(base), '-1'], capture_output=True, text=True)
    out = r.stdout.strip()
    if out != '-1':
        print(json.dumps({"verdict": "fail", "witness": f"base={base}, got '{out}'"}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": "all 35 bases produce '-1'"}))