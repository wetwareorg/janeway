import json, os, sys, importlib.util

SRC = os.environ["JANEWAY_SRC"]

spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

x = "1"
encoded = rle.encode(x)
decoded = rle.decode(encoded)
if decoded != x:
    print(json.dumps({"verdict": "fail", "witness": {"input": x, "encoded": encoded, "decoded": decoded}}))
    sys.exit(0)

print(json.dumps({"verdict": "pass", "witness": "tested 1 input"}))