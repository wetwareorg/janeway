import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
# 2147483647 in base 2 is 31 ones
res = subprocess.run(['./itoa', '2', '2147483647'], capture_output=True, text=True)
if res.stdout.strip() == '1' * 31:
    print('{"verdict": "pass", "witness": "2147483647"}')
else:
    print('{"verdict": "fail", "witness": "2147483647"}')