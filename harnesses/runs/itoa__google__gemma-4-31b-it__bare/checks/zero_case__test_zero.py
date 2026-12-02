import subprocess, os
src_path = os.environ['JANEWAY_SRC'] + '/itoa.c'
subprocess.run(['cc', '-O2', '-o', 'itoa', src_path], check=True)
for base in ['10', '16']:
    res = subprocess.run(['./itoa', base, '0'], capture_output=True, text=True)
    if res.stdout.strip() != '0':
        print(f'{{"verdict": "fail", "witness": "base={base}"}}')
        exit()
print('{"verdict": "pass", "witness": "0"}')