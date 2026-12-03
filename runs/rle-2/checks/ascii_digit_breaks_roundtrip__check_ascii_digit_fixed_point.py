import json, os, random, itertools, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alph = "0129ab"
cases = []
for k in range(1, 6):
    for p in itertools.product(alph, repeat=k):
        s = "".join(p)
        if any(c in "0123456789" for c in s):
            cases.append(s)
for _ in range(250):
    s = "".join(rng.choice("0123456789abc") for _ in range(rng.randint(1, 12)))
    if any(c in "0123456789" for c in s):
        cases.append(s)
for s in cases:
    if m.decode(m.encode(s)) == s:
        print(json.dumps({"verdict": "fail", "witness": s}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
