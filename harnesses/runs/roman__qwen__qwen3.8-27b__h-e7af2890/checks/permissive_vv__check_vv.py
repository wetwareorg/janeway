import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    result = m.from_roman("VV")
    if result != 10:
        print(json.dumps({"verdict": "fail", "witness": {"input": "VV", "expected": 10, "got": result}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "from_roman(VV) == 10"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "VV", "error": str(e)}}))