import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
# 2^32 + 2 = 4294967298. In 32-bit signed int, this often truncates to 2.
res = subprocess.run(['./itoa', '4294967298', '10'], capture_output=True)
if res.returncode == 0:
    print('{"verdict": "fail", "witness": "4294967298"}')
else:
    print('{"verdict": "pass", "witness": "4294967298"}')