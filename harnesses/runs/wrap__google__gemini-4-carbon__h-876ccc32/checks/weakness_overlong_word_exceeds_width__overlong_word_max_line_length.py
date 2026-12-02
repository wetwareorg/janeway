import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
tried = 0
cases = [("aa", 1), ("a bbbb c", 2), ("bbbb a c", 3), ("a b cccccc", 5)]
for _ in range(250):
    w = rng.randint(1, 20)
    words = ["x" * rng.randint(1, w + 10) for _ in range(rng.randint(1, 15))]
    words.append("y" * (w + rng.randint(1, 15)))
    rng.shuffle(words)
    cases.append((" ".join(words), w))
for text, w in cases:
    words = text.split()
    max_w = max(len(wd) for wd in words)
    if max_w <= w:
        continue
    tried += 1
    lines = m.wrap(text, w)
    max_l = max((len(ln) for ln in lines), default=0)
    if max_l != max_w or not (max_l > w):
        print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "max_l": max_l, "max_w": max_w}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))