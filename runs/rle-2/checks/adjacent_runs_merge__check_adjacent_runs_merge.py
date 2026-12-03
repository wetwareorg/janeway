import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
pool = "abcXYZ \n🐍"
pairs = [("a", "a"), ("a" * 9, "a"), ("ba", "ab"), (" ", "  ")]
for _ in range(300):
    ch = rng.choice(pool)
    x0 = "".join(rng.choice(pool) for _ in range(rng.randint(0, 12))) + ch
    x1 = ch + "".join(rng.choice(pool) for _ in range(rng.randint(0, 12)))
    pairs.append((x0, x1))
for x0, x1 in pairs:
    if m.encode(x0 + x1) == m.encode(x0) + m.encode(x1):
        print(json.dumps({"verdict": "fail", "witness": [x0, x1]}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
