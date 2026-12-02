import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
allow = set("IVXLCDM")
rng = random.Random(0)
xs = [1, 3999] + [rng.randint(1, 3999) for _ in range(200)] + list(range(1, 4000))
for n in xs:
    s = m.to_roman(n)
    if not isinstance(s, str) or s == "" or any(c not in allow for c in s):
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "s": s}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs)}))
