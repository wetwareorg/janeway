import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alphabet = "abcd \n\t\r\u2603"
samples = ["", "   ", "x", "x\ry\nz"] + ["".join(rng.choices(alphabet, k=rng.randint(0, 60))) for _ in range(250)]
tried = 0
for s in samples:
    for w in [1, 3, 10, 2**31 - 1]:
        tried += 1
        if m.fill(s, w) != "\n".join(m.wrap(s, w)):
            print(json.dumps({"verdict": "fail", "witness": {"text": s, "width": w}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))