import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
result = m.from_roman("")
if result != 0:
    print(json.dumps({"verdict": "fail", "witness": {"input": "", "result": result}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "from_roman('') == 0"}))