import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
blanks = ["", " ", "\n", "\t\n ", "\u00a0", "\u2028\u3000"]
for i in range(200):
    blanks.append("".join(rng.choice(" \t\n\r\u00a0") for _ in range(rng.randint(0, 12))))
n = 0
for t in blanks:
    for w in (1, 2, 70, rng.randint(1, 50)):
        n += 1
        got = m.fill(t, w)
        if got != "":
            print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "got": got}}))
            raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
