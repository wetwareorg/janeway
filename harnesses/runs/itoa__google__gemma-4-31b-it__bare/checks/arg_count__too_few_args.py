import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
res = subprocess.run(['./itoa', '10'], capture_output=True)
if res.returncode == 2:
    print('{"verdict": "pass", "witness": "argc=2"}')
else:
    print('{"verdict": "fail", "witness": "argc=2"}')