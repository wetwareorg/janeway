import importlib.util
import sys
import os

# Load the SRC
spec = importlib.util.spec_from_file_location('rle', os.path.join(os.environ['JANEWAY_SRC'], 'rle.py'))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

def repeat(char, n):
    return char * n

try:
    x0 = -1
    x1 = 'a'
    # The claim: decode(str(x0) + x1) == repeat(x1, x0)
    # str(-1) + 'a' is '-1a'
    # decode('-1a') will crash because it encounters '-' before any digits
    result = rle.decode(str(x0) + x1)
    expected = repeat(x1, x0)
    if result == expected:
        print('{"verdict": "pass", "witness": "x0=-1, x1=a"}')
    else:
        print(f'{"verdict": "fail", "witness": "x0={x0}, x1={x1}"}')
except Exception as e:
    print(f'{{"verdict": "fail", "witness": "x0={x0}, x1={x1}, error={type(e).__name__}"}}')
