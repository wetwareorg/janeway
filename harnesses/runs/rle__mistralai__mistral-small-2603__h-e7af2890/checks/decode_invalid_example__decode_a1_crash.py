import json, os, sys, importlib.util

SRC = os.environ["JANEWAY_SRC"]

spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

try:
    result = rle.decode("a1")
    if result != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": "a1", "result": result}}))
        sys.exit(0)
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": "a1", "exception": str(e)}}))
    sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "decode('a1') did not crash and returned empty string"}))