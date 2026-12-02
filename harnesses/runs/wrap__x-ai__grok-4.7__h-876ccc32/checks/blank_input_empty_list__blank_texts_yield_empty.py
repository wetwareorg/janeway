import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
blanks = ["", " ", "\t", "\n", "\r\n", " \t\n", "\u00a0", "\u2028", "\u3000", "\f\v"]
widths = [1, 2, 5, 70, 2**31-1]
n = 0
for i in range(200):
    blanks.append("".join(rng.choice(" \t\n\r\f\v\u00a0") for _ in range(rng.randint(0, 15))))
    widths.append(rng.randint(1, 200))
for t in blanks:
    for w in (1, rng.randint(1, 100), 2**31-1):
        n += 1
        got = m.wrap(t, w)
        if got != []:
            print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "got": got}}))
            raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
