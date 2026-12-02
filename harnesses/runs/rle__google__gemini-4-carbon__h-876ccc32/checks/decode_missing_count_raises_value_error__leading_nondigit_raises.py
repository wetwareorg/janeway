import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
starters = ["a", "-", "+", " ", "\n", "\0", "½", "Ⅳ", "😀"]
tails = ["", "1a", "123", "b", "-1a"]
cases = [(c, t) for c in starters if not c.isdigit() for t in tails]
for _ in range(220):
    c = rng.choice(starters)
    t = "".join(rng.choice("012ab- ") for _ in range(rng.randint(0, 10)))
    cases.append((c, t))
for x0, x1 in cases:
    try:
        got = rle.decode(x0 + x1)
        print(json.dumps({"verdict": "fail", "witness": {"in": x0 + x1, "returned": got}}))
        raise SystemExit(0)
    except ValueError:
        pass
print(json.dumps({"verdict": "pass", "witness": len(cases)}))