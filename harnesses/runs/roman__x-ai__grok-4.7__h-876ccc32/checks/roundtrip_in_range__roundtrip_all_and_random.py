import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
xs = [1, 2, 3, 4, 5, 9, 10, 40, 49, 50, 90, 99, 400, 900, 999, 1994, 3998, 3999]
rng = random.Random(0)
xs += [rng.randint(1, 3999) for _ in range(200)]
xs += list(range(1, 4000))
seen = 0
for n in xs:
    got = m.from_roman(m.to_roman(n))
    seen += 1
    if got != n:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "got": got, "roman": m.to_roman(n)}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": seen}))
