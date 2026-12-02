import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
word = "a" * 50
result = m.wrap(word, 10)
if len(result) != 1:
    print(json.dumps({"verdict": "fail", "witness": {"text": word, "width": 10, "result": result}}))
elif len(result[0]) <= 10:
    print(json.dumps({"verdict": "fail", "witness": {"text": word, "width": 10, "line": result[0]}}))
else:
    print(json.dumps({"verdict": "pass", "witness": {"text": word, "width": 10, "line_len": len(result[0])}}))
