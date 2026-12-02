import json, os, importlib.util, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
test_vals = [1, 2, 3, 3999] + [rng.randint(1, 3999) for _ in range(200)]
for n in test_vals:
    s = m.to_roman(n)
    if len(s) == 0:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "result": s}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": f"tested {len(test_vals)} values, all non-empty"}))