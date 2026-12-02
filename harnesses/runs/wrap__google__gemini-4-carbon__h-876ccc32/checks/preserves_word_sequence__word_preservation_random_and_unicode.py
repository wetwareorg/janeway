import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alphabet = "abcXYZ012!@#\u00e9\u2603\u00a0\u200b\t\n\r "
samples = ["", "a", "a b c", "\u200b \u200b"] + ["".join(rng.choices(alphabet, k=rng.randint(0, 80))) for _ in range(250)]
tried = 0
for s in samples:
    for w in [1, 2, 5, 15, 2**31 - 1]:
        tried += 1
        out = m.fill(s, w)
        if out.split() != s.split():
            print(json.dumps({"verdict": "fail", "witness": {"text": s, "width": w, "out": out}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))