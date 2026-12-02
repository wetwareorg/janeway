import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
res = subprocess.run(['./itoa', '10', '-2147483648'], capture_output=True, text=True)
if res.stdout.strip() != '-2147483648':
    print('{"verdict": "pass", "witness": "-2147483648"}')
else:
    print('{"verdict": "fail", "witness": "-2147483648"}')