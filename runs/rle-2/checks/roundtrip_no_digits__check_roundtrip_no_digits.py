import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
non_digits = [c for c in ["a", "b", " ", "\n", "\0", "\u2155", "\u2160", "\u4e00", "\U0001f600"] if not c.isdigit()]
cases = ["", "a", "aa", "ab", "\u2155" * 3, "\0\n\t"]
for _ in range(250):
    cases.append("".join(rng.choice(non_digits) * rng.randint(1, 15) for _ in range(rng.randint(0, 10))))
for x in cases:
    if any(ch.isdigit() for ch in x):
        continue
    try:
        got = m.decode(m.encode(x))
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "error": repr(exc)}})); raise SystemExit
    if got != x:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
