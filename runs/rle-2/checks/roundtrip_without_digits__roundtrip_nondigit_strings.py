import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alpha = "abcXYZ \t\n\x00-+_!😀Ⅳ½é"
cases = ["", "a", " ", "\x00", "\n", "Ⅳ", "½", "😀", "a" * 15, "x" * 150, "Ⅳ" * 12 + "½"]
for _ in range(220):
    cases.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 50))))
for s in cases:
    got = m.decode(m.encode(s))
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": [s, got]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
