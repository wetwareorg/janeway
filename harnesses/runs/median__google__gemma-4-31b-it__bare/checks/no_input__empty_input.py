import subprocess
import os

src_path = os.environ['JANEWAY_SRC'] + '/median.c'
subprocess.run(['gcc', '-O2', '-o', 'median', src_path], check=True)

proc = subprocess.Popen(['./median'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
stdout, stderr = proc.communicate(input=b'')
exit_code = proc.returncode

if exit_code == 1:
    print('{"verdict": "pass", "witness": "empty input"}')
else:
    print(f'{{"verdict": "fail", "witness": "exit_code {exit_code}"}}')