import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
alpha = "IVXLCDM"
rng = random.Random(0)
xs = ["", "I", "i", "IVXLCDM", "ivxlcdm"]
for _ in range(200):
    n = rng.randint(0, 12)
    xs.append("".join(rng.choice(alpha) for _ in range(n)))
for s in xs:
    lo, up = m.from_roman(s.lower()), m.from_roman(s.upper())
    if lo != up:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "lo": lo, "up": up}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs)}))
