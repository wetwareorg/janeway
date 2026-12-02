import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
ws_chars = [" ", "\t", "\n", "\r", "\x0b", "\x0c", "\u00a0", "\u2000", "\u2028", "\u2029", "\u3000"]
samples = ["", " ", "\n\t\r", "\u00a0\u3000"] + ["".join(rng.choices(ws_chars, k=rng.randint(0, 50))) for _ in range(200)]
widths = [1, 2, 70, 2**31 - 1]
tried = 0
for s in samples:
    if len(s.split()) != 0:
        continue
    for w in widths:
        tried += 1
        w_res = m.wrap(s, w)
        f_res = m.fill(s, w)
        if w_res != [] or f_res != "":
            print(json.dumps({"verdict": "fail", "witness": {"text": s, "width": w, "wrap": w_res, "fill": f_res}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))