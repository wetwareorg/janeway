import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
pairs = [("a", "a"), ("aa", "a"), ("ba", "ab"), ("🐍", "🐍")]
merged = 0
for x0, x1 in pairs:
    lhs = rle.encode(x0 + x1)
    rhs = rle.encode(x0) + rle.encode(x1)
    if lhs != rhs:
        merged += 1
if merged == 0 or rle.encode("a" + "a") != "2a":
    print(json.dumps({"verdict": "fail", "witness": [rle.encode("aa"), rle.encode("a") + rle.encode("a")]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": merged}))
