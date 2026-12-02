import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
alpha = [c for c in ["a", "b", "z", " ", "\n", "\0", "-", "½", "Ⅳ", "〇", "é", "🐍"] if not c.isdigit()]
cases = ["", "a", "aa", "ab", "½", "ⅣⅣ〇", "\0\0\n"]
for _ in range(300):
    cases.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 40))))
for x in cases:
    if any(c.isdigit() for c in x): continue
    try:
        rt = rle.decode(rle.encode(x))
    except Exception as ex:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "err": str(ex)}})); sys.exit(0)
    if rt != x:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": rt}})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
