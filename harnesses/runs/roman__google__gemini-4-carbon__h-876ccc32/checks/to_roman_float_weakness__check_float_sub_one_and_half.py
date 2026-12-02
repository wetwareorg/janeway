import importlib.util, json, math, os, random, sys
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
floats_01 = [sys.float_info.min, 1e-300, 1e-16, 0.5, math.nextafter(1.0, 0.0)] + [rng.random() for _ in range(250)]
floats_01 = [x for x in floats_01 if 0.0 < x < 1.0]
for x in floats_01:
    got = m.to_roman(x)
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got}}))
        raise SystemExit(0)
for k in range(1, 4000):
    got = m.to_roman(k + 0.5)
    exp = m.to_roman(k)
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"k": k, "got": got, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(floats_01) + 3999}))
