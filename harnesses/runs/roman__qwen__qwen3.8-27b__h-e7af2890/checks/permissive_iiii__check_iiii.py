import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    result = m.from_roman("IIII")
    if result != 4:
        print(json.dumps({"verdict": "fail", "witness": {"input": "IIII", "expected": 4, "got": result}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "from_roman(IIII) == 4"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "IIII", "error": str(e)}}))