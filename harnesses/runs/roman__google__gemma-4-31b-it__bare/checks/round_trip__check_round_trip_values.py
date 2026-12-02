import importlib.util
import os

spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

test_values = [1, 4, 9, 40, 90, 400, 900, 1994, 3999]
for n in test_values:
    if roman.from_roman(roman.to_roman(n)) != n:
        print(f'{"verdict": "fail", "witness": {n}}')
        exit()

print('{"verdict": "pass", "witness": "test_values"}')
