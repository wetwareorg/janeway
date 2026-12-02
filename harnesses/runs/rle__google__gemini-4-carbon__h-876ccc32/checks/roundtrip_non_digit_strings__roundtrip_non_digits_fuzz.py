import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
pool = ["a", "b", "\n", "\r", "\0", "-", "+", " ", "½", "Ⅳ", "😀", "Ω"]
cases = ["", "a", "\0", "½" * 15, "Ⅳ" * 100, "a" * 12 + "b" * 1]
for _ in range(250):
    s = "".join(rng.choice(pool) * rng.randint(1, 25) for _ in range(rng.randint(0, 12)))
    if not any(c.isdigit() for c in s):
        cases.append(s)
for s in cases:
    got = rle.decode(rle.encode(s))
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))