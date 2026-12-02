import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
res = subprocess.run(['./itoa', '10', '-123'], capture_output=True, text=True)
if res.stdout.strip() == '-123':
    print('{"verdict": "pass", "witness": "-123"}')
else:
    print('{"verdict": "fail", "witness": "-123"}')