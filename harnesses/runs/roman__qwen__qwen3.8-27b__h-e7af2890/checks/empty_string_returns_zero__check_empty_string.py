import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
try:
    result = m.from_roman("")
    if result != 0:
        print(json.dumps({"verdict": "fail", "witness": {"input": "", "expected": 0, "got": result}}))
    else:
        print(json.dumps({"verdict": "pass", "witness": "from_roman('') == 0"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "", "error": str(e)}}))