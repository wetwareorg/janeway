import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
tried = 0
cases = [("a b c", 1), ("aa bb cc", 5), ("aaaa b c", 3), ("a bbbb c", 3)]
for _ in range(250):
    w = rng.randint(1, 20)
    words = ["w" * rng.randint(1, w + 5) for _ in range(rng.randint(2, 25))]
    cases.append((" ".join(words), w))
for text, w in cases:
    tried += 1
    lines = m.wrap(text, w)
    for i in range(len(lines) - 1):
        fw = lines[i + 1].split()[0]
        if not (len(lines[i]) + 1 + len(fw) > w):
            print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "i": i, "lines": lines}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))