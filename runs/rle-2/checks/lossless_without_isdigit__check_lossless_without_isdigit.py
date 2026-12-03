import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

rng = random.Random(0)
alphabet = ["a", "b", " ", "\n", "\x00", "-", "\u00bd", "\u2163", "\u2603", "\U0001f600"]
samples = ["", "a", "aa", "ab", "a" * 12, "\u00bd\u2163", "\n\n\x00"]
for _ in range(250):
    s = "".join(rng.choice(alphabet) * rng.randint(1, 15) for _ in range(rng.randint(0, 8)))
    samples.append(s)

for s in samples:
    assert not any(c.isdigit() for c in s)
    got = m.decode(m.encode(s))
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
