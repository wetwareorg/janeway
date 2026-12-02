import importlib.util
import os

spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

if roman.from_roman("IV") == 4:
    print('{"verdict": "pass", "witness": "IV"}')
else:
    print('{"verdict": "fail", "witness": "IV"}')
