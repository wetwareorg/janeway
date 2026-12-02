import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
result = m.encode("aaab")
if result != "3a1b":
    print(json.dumps({"verdict": "fail", "witness": {"input": "aaab", "expected": "3a1b", "got": result}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "encode('aaab') == '3a1b'"}))
