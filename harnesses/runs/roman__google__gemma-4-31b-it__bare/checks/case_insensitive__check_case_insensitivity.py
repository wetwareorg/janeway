import importlib.util
import os

spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

test_strings = ["iv", "IV", "mcmxciv", "MCMXCIV", "xL", "XL"]
for s in test_strings:
    if roman.from_roman(s) != roman.from_roman(s.upper()):
        print(f'{"verdict": "fail", "witness": "{s}"}')
        exit()

print('{"verdict": "pass", "witness": "test_strings"}')
