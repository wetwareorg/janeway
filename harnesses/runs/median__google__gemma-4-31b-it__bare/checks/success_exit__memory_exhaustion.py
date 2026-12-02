import subprocess
import os

src_path = os.environ['JANEWAY_SRC'] + '/median.c'
subprocess.run(['gcc', '-O2', '-o', 'median', src_path], check=True)

# We try to feed a very large number of integers to trigger a crash.
# 10^9 integers would require ~4GB of memory, likely exceeding sandbox limits
# or triggering the signed integer overflow of 'cap' (which happens at 2^30).
proc = subprocess.Popen(['./median'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

chunk = b'1 ' * 1000000
try:
    # Send 1000 chunks of 1M integers = 1 billion integers
    for _ in range(1000):
        proc.stdin.write(chunk)
except BrokenPipeError:
    pass

proc.stdin.close()
proc.wait(timeout=30)
exit_code = proc.returncode

if exit_code != 0:
    print(f'{{"verdict": "fail", "witness": "exit_code {exit_code} with huge input"}}')
else:
    print('{"verdict": "pass", "witness": "survived huge input"}')