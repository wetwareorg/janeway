import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
non_digits = ["a", "b", " ", "\n", "\u2155", "\U0001f600"]
digits = ["0", "1", "9", "\u00b2", "\u0660"]
pairs = [("", ""), ("", "0"), ("", "99999"), ("", "\u00b2"), ("a", ""), ("aaab", "12345"), ("aaab", "\u00b2")]
for _ in range(250):
    x0 = "".join(rng.choice(non_digits) * rng.randint(1, 5) for _ in range(rng.randint(0, 6)))
    x1 = "".join(rng.choice(digits) for _ in range(rng.randint(0, 10)))
    pairs.append((x0, x1))
for x0, x1 in pairs:
    try:
        got = m.decode(m.encode(x0) + x1)
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "error": repr(exc)}})); raise SystemExit
    if got != x0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "got": got}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
