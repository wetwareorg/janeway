import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
result = m.encode("a" * 10)
if result != "10a":
    print(json.dumps({"verdict": "fail", "witness": {"input": "a"*10, "expected": "10a", "got": result}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "encode('aaaaaaaaaa') == '10a'"}))
