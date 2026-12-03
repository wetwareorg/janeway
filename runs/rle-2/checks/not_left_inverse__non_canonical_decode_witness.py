import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cands = ["0", "0a", "01a", "2a2a", "2a3", "٢a"]
for _ in range(200):
    cands.append(f"0{rng.randint(0, 5)}{rng.choice('abc😀')}")
hits = 0
for s in cands:
    try:
        d = m.decode(s)
    except ValueError:
        continue
    if m.encode(d) != s:
        hits += 1
if hits == 0:
    print(json.dumps({"verdict": "fail", "witness": 0})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": hits}))
