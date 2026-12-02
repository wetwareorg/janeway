import importlib.util
import os

spec = importlib.util.spec_from_file_location("roman", os.path.join(os.environ["JANEWAY_SRC"], "roman.py"))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

try:
    res1 = roman.to_roman(1)
    res2 = roman.to_roman(3999)
    # These should return strings
    if not isinstance(res1, str) or not isinstance(res2, str):
        print('{"verdict": "fail", "witness": "boundaries not strings"}')
        exit()
    
    # These should raise ValueError
    try:
        roman.to_roman(0)
        print('{"verdict": "fail", "witness": 0}')
        exit()
    except ValueError:
        pass
    
    try:
        roman.to_roman(4000)
        print('{"verdict": "fail", "witness": 4000}')
        exit()
    except ValueError:
        pass
    
    print('{"verdict": "pass", "witness": "1, 3999, 0, 4000"}')
except Exception as e:
    print(f'{"verdict": "fail", "witness": "{str(e)}"}')
