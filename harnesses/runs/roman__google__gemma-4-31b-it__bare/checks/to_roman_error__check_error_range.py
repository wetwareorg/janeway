import importlib.util
import os

spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

for n in [0, 4000, -1, 5000]:
    try:
        roman.to_roman(n)
        print(f'{"verdict": "fail", "witness": {n}}')
        exit()
    except ValueError:
        pass

print('{"verdict": "pass", "witness": "0, 4000, -1, 5000"}')
