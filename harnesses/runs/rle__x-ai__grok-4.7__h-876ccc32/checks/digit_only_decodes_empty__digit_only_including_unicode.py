import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
digits = [c for c in "0123456789\u00b2\u00b3\u0660\u0665\uff10\uff19" if c.isdigit()]
samples = ["", "0", "12", "000", "\u00b2", "\u0660\u0661"]
for _ in range(200):
    samples.append("".join(rng.choice(digits) for _ in range(rng.randint(0, 20))))
for s in samples:
    if s and not all(ch.isdigit() for ch in s):
        continue
    try:
        got = m.decode(s)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "err": type(e).__name__, "msg": str(e)}}))
        raise SystemExit
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(samples)}}))
