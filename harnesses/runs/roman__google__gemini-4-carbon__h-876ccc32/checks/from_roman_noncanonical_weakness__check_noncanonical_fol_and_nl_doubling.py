import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
fixed = [("IIII", 4), ("IC", 99), ("VX", 5)]
for s, exp in fixed:
    if m.from_roman(s) != exp:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": m.from_roman(s), "exp": exp}}))
        raise SystemExit(0)
for n in range(1, 4000):
    got = m.from_roman("M" + m.to_roman(n))
    if got != 1000 + n:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "got": got}}))
        raise SystemExit(0)
val = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
rng = random.Random(0)
for _ in range(300):
    s = "".join(rng.choice("IVXLCDM") for _ in range(rng.randint(1, 10)))
    if val[s[-1]] >= val[s[0]]:
        if m.from_roman(s + s) != 2 * m.from_roman(s):
            print(json.dumps({"verdict": "fail", "witness": {"s": s, "ss": m.from_roman(s + s), "2s": 2 * m.from_roman(s)}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 4303}))
