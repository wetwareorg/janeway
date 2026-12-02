import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
ws = [" ", "  ", "\n\n", "\t\r\n", "\u00a0", "\u3000"]
tried = 0
for _ in range(250):
    words = ["a" * rng.randint(1, 8) for _ in range(rng.randint(0, 20))]
    s1 = " ".join(words)
    s2 = rng.choice(ws) + "".join(wd + rng.choice(ws) for wd in words)
    w = rng.randint(1, 20)
    tried += 1
    if s1.split() == s2.split() and m.wrap(s1, w) != m.wrap(s2, w):
        print(json.dumps({"verdict": "fail", "witness": {"s1": s1, "s2": s2, "width": w}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))