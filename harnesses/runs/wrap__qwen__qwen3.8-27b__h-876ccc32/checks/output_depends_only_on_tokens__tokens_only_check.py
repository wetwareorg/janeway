import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
seps = [" ", "  ", "\t", "\n", " \n ", "\t\n", "   "]
for _ in range(200):
    n = rng.randint(1, 8)
    words = ["w" * rng.randint(1, 15) for _ in range(n)]
    sep1 = rng.choice(seps)
    sep2 = rng.choice(seps)
    text1 = sep1.join(words)
    text2 = sep2.join(words)
    w = rng.randint(1, 30)
    r1 = m.wrap(text1, w)
    r2 = m.wrap(text2, w)
    if r1 != r2:
        print(json.dumps({"verdict": "fail", "witness": {"text1": repr(text1), "text2": repr(text2), "width": w, "r1": r1, "r2": r2}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "200 random pairs with varied whitespace"}))
