import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
# Test whether unicode superscripts/numerals or standard non-digit strings fail roundtrip
candidates = ["", "a", "a" * 15, "ab" * 12, "\x00\n\t", "\u2153", "\u2160", "\U0001f600" * 10]
alpha = [c for c in "abcXYZ \n\t\x00-+_\u03b1\u2153\U0001f600" if not c.isdigit()]
for _ in range(250):
    candidates.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 40))))
for s in candidates:
    if not any(ch.isdigit() for ch in s):
        rt = m.decode(m.encode(s))
        if rt != s:
            print(json.dumps({"verdict": "fail", "witness": {"s": s, "encoded": m.encode(s), "decoded": rt}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
