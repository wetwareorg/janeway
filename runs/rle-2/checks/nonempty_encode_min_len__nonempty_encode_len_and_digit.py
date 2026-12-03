import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alpha = "ab09 \n\x00-😀²٢Ⅳ"
cases = ["a", "0", "\x00", "\n", "😀", "²", "Ⅳ", str(-2**31), str(2**31 - 1)]
for _ in range(220):
    cases.append("".join(rng.choice(alpha) for _ in range(rng.randint(1, 40))))
for s in cases:
    e = m.encode(s)
    if len(e) < 2 or not e[0].isdigit():
        print(json.dumps({"verdict": "fail", "witness": [s, e]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
