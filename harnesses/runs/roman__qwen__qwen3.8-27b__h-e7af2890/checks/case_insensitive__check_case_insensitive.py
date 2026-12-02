import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    result = m.from_roman("mcmxciv")
    if result != 1994:
        print(json.dumps({"verdict": "fail", "witness": {"input": "mcmxciv", "expected": 1994, "got": result}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "from_roman(mcmxciv) == 1994"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "mcmxciv", "error": str(e)}}))