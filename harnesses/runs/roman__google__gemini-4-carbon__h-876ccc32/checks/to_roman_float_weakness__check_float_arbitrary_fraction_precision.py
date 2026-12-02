import importlib.util, json, math, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
checked = 0
for k in range(1, 4000):
    candidates = [
        math.nextafter(float(k), math.inf),
        math.nextafter(float(k + 1), -math.inf),
        k + 0.9999999999999,
        k + rng.uniform(1e-12, 1.0 - 1e-12),
    ]
    for x in candidates:
        if int(math.floor(x)) == k and x > k and x < k + 1:
            checked += 1
            got = m.to_roman(x)
            exp = m.to_roman(k)
            if got != exp:
                print(json.dumps({"verdict": "fail", "witness": {"x": repr(x), "k": k, "got": got, "expected": exp}}))
                raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": checked}))
