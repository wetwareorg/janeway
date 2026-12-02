import subprocess, os, json
src_dir = os.environ['JANEWAY_SRC']
c_file = os.path.join(src_dir, 'itoa.c')
if not os.path.exists(c_file):
    raise FileNotFoundError('itoa.c not found')
binary = '/tmp/itoa_test6'
subprocess.run(['gcc', '-O2', '-o', binary, c_file], check=True)
r = subprocess.run([binary, '36', '36'], capture_output=True, text=True)
out = r.stdout.strip()
if out != '10':
    print(json.dumps({"verdict": "fail", "witness": f"got '{out}' instead of '10'"}))
else:
    print(json.dumps({"verdict": "pass", "witness": "itoa 36 36 -> 10"}))