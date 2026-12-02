import os
import subprocess
import json

src_path = os.environ['JANEWAY_SRC']
subprocess.run(['gcc', '-O2', '-o', 'itoa', os.path.join(src_path, 'itoa.c')], check=True)
result = subprocess.run(['./itoa', '2', '-2147483648'], capture_output=True, text=True)
if result.returncode != 0 or '100000000000000000000000000000000' not in result.stdout:
    print(json.dumps({"verdict": "fail", "witness": -2147483648}))
else:
    print(json.dumps({"verdict": "pass", "witness": "INT_MIN_base2"}))