import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

rng = random.Random(0)
samples = ["a", "0", " ", "\x00", "\n", "\u00b2", "\U0001f600", "ab", "a" * 100]
for _ in range(250):
    samples.append("".join(chr(rng.randint(0, 1000)) for _ in range(rng.randint(1, 20))))

for s in samples:
    enc = m.encode(s)
    if enc == "" or not enc[0].isdigit():
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "enc": enc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
