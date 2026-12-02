import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cands = ["\u00b2", "\u00b9", "\uff11", "\u0661", "0", "9"]
samples = [c + "a" for c in cands] + ["a" + c for c in cands] + ["1", "12x", "x1y"]
for _ in range(200):
    body = "".join(rng.choice("ab01\u00b2") for _ in range(rng.randint(1, 12)))
    samples.append(body)
tried = 0
for s in samples:
    if not any(ch.isdigit() for ch in s):
        continue
    tried += 1
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "enc": m.encode(s), "err": type(e).__name__, "msg": str(e)}}))
        raise SystemExit
    if got == s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": tried}}))
