import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

rng = random.Random(0)
samples = ["\u00b2a", "\u2081x", "\U00010a40z", "1", "0", "1a", "0a", "11a", "22", "10a", "a0", "00a"]
chars = ["0", "1", "2", "9", "a", "b", "\u00b2", "\u0661"]
for _ in range(300):
    s = "".join(rng.choice(chars) for _ in range(rng.randint(1, 8)))
    if any(c.isdigit() for c in s):
        samples.append(s)

for s in samples:
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": m.encode(s), "exception": repr(e)}}))
        raise SystemExit(0)
    if got == s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
