import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
if m.encode("") != "":
    print(json.dumps({"verdict": "fail", "witness": {"s": "", "got": m.encode("")}}))
    raise SystemExit
pool = [chr(c) for c in range(0, 128)] + ["\u00b2", "\U0001f600"]
samples = ["a", "0", "\n", "\u00b2", "a" * 100, "ab"]
for _ in range(200):
    samples.append("".join(rng.choice(pool) for _ in range(rng.randint(1, 30))))
for s in samples:
    got = m.encode(s)
    if len(s) > 0 and len(got) < 2:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": len(samples) + 1}}))
