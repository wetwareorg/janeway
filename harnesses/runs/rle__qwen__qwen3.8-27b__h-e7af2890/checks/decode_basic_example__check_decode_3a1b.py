import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
result = m.decode("3a1b")
if result != "aaab":
    print(json.dumps({"verdict": "fail", "witness": {"input": "3a1b", "expected": "aaab", "got": result}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "decode('3a1b') == 'aaab'"}))
