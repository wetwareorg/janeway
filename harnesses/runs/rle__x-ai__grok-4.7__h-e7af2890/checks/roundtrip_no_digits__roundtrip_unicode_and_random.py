import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
alpha = "abcXYZ\n\t \u00e9\u03b1\u2603"
cases = ["", "a", "ab", "aaa", "\u00e9" * 12, "a" * 100]
for n in range(40):
    cases.append("".join(rng.choice(alpha) for _ in range(rng.randint(0, 30))))
for s in cases:
    if any(ch.isdigit() for ch in s):
        continue
    got = m.decode(m.encode(s))
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "enc": m.encode(s), "got": got}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": len(cases)}}))
