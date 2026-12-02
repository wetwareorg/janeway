import importlib.util, json, os
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
allowed = set("IVXLCDM")
candidates = [True] + list(range(1, 4000))
for n in candidates:
    s = m.to_roman(n)
    if not isinstance(s, str) or len(s) < 1 or not set(s).issubset(allowed):
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "out": repr(s)}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
