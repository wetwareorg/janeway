import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alpha = [chr(c) for c in list(range(32, 127)) + [0, 9, 10, 0x20AC, 0x1F600] if not chr(c).isdigit()]
samples = ["", "a", "aaab", "\n", " ", alpha[0] * 50, "ab" * 20]
for _ in range(200):
    n = rng.randint(0, 40)
    samples.append("".join(rng.choice(alpha) for _ in range(n)))
for s in samples:
    if any(ch.isdigit() for ch in s):
        continue
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "err": type(e).__name__}}))
        raise SystemExit
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "enc": m.encode(s)}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(samples)}}))
