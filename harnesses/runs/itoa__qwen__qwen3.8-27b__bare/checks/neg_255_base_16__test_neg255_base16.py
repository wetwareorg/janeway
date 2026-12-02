import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test10'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
r = subprocess.run([binary, '16', '-255'], capture_output=True, text=True)
out = r.stdout.strip()
if out != '-ff':
    print(json.dumps({"verdict": "fail", "witness": f"got '{out}' instead of '-ff'"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "itoa 16 -255 -> -ff"}))