import json, os, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
candidates = ["²a", "³b", "¹x", "⁰z"]
hits = 0
for x in candidates:
    enc = rle.encode(x)
    try:
        rle.decode(enc)
    except ValueError:
        hits += 1
if hits == 0:
    print(json.dumps({"verdict": "fail", "witness": [(x, rle.encode(x)) for x in candidates]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": hits}))
