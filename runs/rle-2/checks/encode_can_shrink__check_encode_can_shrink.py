import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for n in [3, 4, 10, 100]:
    s = "a" * n
    enc = m.encode(s)
    if enc != f"{n}a" or not (len(enc) < len(s)):
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "enc": enc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
