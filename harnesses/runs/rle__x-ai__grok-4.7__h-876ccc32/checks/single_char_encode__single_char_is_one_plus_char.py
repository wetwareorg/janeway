import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
samples = [chr(c) for c in range(0, 128)] + ["\u00b2", "\u20ac", "\U0001f600"]
for _ in range(200):
    samples.append(chr(rng.randint(0, 127)))
for s in samples:
    if len(s) != 1:
        continue
    got = m.encode(s)
    if got != "1" + s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got, "exp": "1" + s}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(samples)}}))
