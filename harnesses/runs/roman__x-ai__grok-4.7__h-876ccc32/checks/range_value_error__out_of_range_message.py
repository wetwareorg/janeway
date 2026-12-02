import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
msg = "roman numerals cover 1..3999"
rng = random.Random(0)
xs = [0, -1, 4000, 4001, -2**31, 2**31 - 1, 2**31, 10**18, -10**18]
for _ in range(200):
    xs.append(rng.choice([rng.randint(-10**9, 0), rng.randint(4000, 10**9)]))
for n in xs:
    try:
        got = m.to_roman(n)
    except ValueError as e:
        if str(e) != msg:
            print(json.dumps({"verdict": "fail", "witness": {"n": n, "msg": str(e)}}))
            sys.exit(0)
    else:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "got": got}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(xs)}))
