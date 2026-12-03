import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

rng = random.Random(0)
samples = ["aaa", "aaaa", "b" * 10, "", "a", "aa", "ab", "abc"]
for _ in range(200):
    samples.append("".join(rng.choice("abc\u2603") for _ in range(rng.randint(1, 20))))

for s in samples:
    if not any(c.isdigit() for c in s):
        enc = m.encode(s)
        if len(s) > len(enc):
            print(json.dumps({"verdict": "fail", "witness": {"x0": s, "len_x0": len(s), "enc": enc, "len_enc": len(enc)}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
