import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cands = ["1", "0", "1a", "22", "²", str(-2**31), str(2**31 - 1)]
for _ in range(200):
    cands.append("".join(rng.choice("ab0129") for _ in range(rng.randint(1, 8))) + rng.choice("0123456789"))
hits = 0
for s in cands:
    enc = m.encode(s)
    try:
        if m.decode(enc) != s: hits += 1
    except ValueError:
        pass
if hits == 0:
    print(json.dumps({"verdict": "fail", "witness": 0})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": hits}))
