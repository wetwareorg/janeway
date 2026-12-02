import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
texts = ["", " ", "a", "a  b", "\n\n", "a\n\nb\tc", "  x  ", "\u00a0\u00a0y"]
for i in range(200):
    texts.append("".join(rng.choice("ab \n\t") for _ in range(rng.randint(0, 40))))
n = 0
for t in texts:
    for w in (1, 2, 3, rng.randint(1, 20)):
        n += 1
        got = m.wrap(t, w)
        if any(line == "" for line in got):
            print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "got": got}}))
            raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
