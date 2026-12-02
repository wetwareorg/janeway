import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
result = m.to_roman(1994)
if result != "MCMXCIV":
    print(json.dumps({"verdict": "fail", "witness": {"input": 1994, "expected": "MCMXCIV", "got": result}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "to_roman(1994) == MCMXCIV"}))