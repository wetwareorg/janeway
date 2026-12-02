import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
tried = 0
cases = [("", 1), ("a", 1), ("a b c", 1), ("ab cd ef", 5), ("ab cd", 5)]
for _ in range(250):
    w = rng.randint(1, 25)
    words = ["z" * rng.randint(1, w) for _ in range(rng.randint(0, 30))]
    cases.append((" ".join(words), w))
for text, w in cases:
    tried += 1
    lines = m.wrap(text, w)
    for i, ln in enumerate(lines):
        if not (1 <= len(ln) <= w):
            print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "idx": i, "line": ln}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))