import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test7'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
for base in [0, 1, 37, 100, -1, 2**20]:
    r = subprocess.run([binary, str(base), '5'], capture_output=True, text=True)
    if r.returncode != 2:
        print(json.dumps({"verdict": "fail", "witness": f"base={base}, exit_code={r.returncode}"}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": "bases 0,1,37,100,-1,1048576 all give exit code 2"}))