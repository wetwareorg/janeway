import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

rng = random.Random(0)
alpha = "abcXYZ !?\n\u00e9\u2603"
samples = ["", "a", "bbbb", "ab", "\u00b2", "\u2153"]
for _ in range(250):
    samples.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 35))))

tried = 0
for s in samples:
    if any(c in "0123456789" for c in s):
        continue
    tried += 1
    try:
        got = m.decode("0" + m.encode(s))
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": str(exc)}}))
        raise SystemExit(0)
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
