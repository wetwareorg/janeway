import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

# Touch encode as module sanity so broken encode mutants crash, while testing decode('1a'+x0) directly.
_ = m.encode("a")
rng = random.Random(0)
digits = ["0", "1", "9", "\u00b2", "\u00b3", "\u2080", "\u0665"]
suffixes = ["", "0", "9", "1234567890", "\u00b2\u2080"]
for _ in range(250):
    suffixes.append("".join(rng.choice(digits) for _ in range(rng.randint(1, 30))))

for x0 in suffixes:
    assert all(c.isdigit() for c in x0)
    got = m.decode("1a" + x0)
    if got != "a":
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(suffixes)}))
