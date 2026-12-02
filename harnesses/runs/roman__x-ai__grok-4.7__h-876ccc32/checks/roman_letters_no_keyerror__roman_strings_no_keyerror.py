import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
alpha = "IVXLCDMivxlcdm"
rng = random.Random(0)
xs = ["", "I", "i", "IVXLCDM", "ivxlcdm", "MmDdCcLlXxVvIi"]
for _ in range(200):
    xs.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 16))))
for s in xs:
    try:
        m.from_roman(s)
    except KeyError:
        print(json.dumps({"verdict": "fail", "witness": s}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs)}))
