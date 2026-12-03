import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

rng = random.Random(0)
chars = "abc0129\u00b2\u0660"
samples = ["", "a", "0", "1a", "a1", "\u00b2", "\u0660a"]
for _ in range(250):
    samples.append("".join(rng.choice(chars) for _ in range(rng.randint(0, 20))))

tried = 0
for s in samples:
    tried += 1
    has_digit = any(c.isdigit() for c in s)
    try:
        rt = m.decode(m.encode(s)) == s
    except Exception:
        rt = False
    if rt != (not has_digit):
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "has_digit": has_digit, "roundtripped": rt}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
