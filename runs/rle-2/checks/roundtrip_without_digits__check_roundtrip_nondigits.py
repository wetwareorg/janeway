import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
pool = ["a", "b", " ", "\n", "\x00", "½", "Ⅳ", "🐍", "-", "+"]
cases = ["", "a", "½", "ⅣⅣ", "   ", "\n\n"]
for _ in range(250):
    cases.append("".join(rng.choice(pool) for _ in range(rng.randint(0, 30))))
for s in cases:
    if any(ch.isdigit() for ch in s):
        continue
    res = m.decode(m.encode(s))
    if res != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": res}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
