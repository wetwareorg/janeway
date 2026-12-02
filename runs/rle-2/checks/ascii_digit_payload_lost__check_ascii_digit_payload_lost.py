import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
e1 = rle.encode("1")
d1 = rle.decode(e1)
e2 = rle.encode("a1")
d2 = rle.decode(e2)
if (e1, d1, e2, d2) != ("11", "", "1a11", "a"):
    print(json.dumps({"verdict": "fail", "witness": [e1, d1, e2, d2]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": [e1, d1, e2, d2]}))
