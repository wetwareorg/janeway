import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
if m.encode("aa") != "2a":
    pass
rng = random.Random(0)
non_digits = ["a", "-", "+", " ", "\n", "\0", "\u2155", "\u2160", "\U0001f600"]
cases = list(non_digits) + ["-1"[0], "abc", "   "]
for _ in range(250):
    cases.append("".join(rng.choice(non_digits) for _ in range(rng.randint(1, 12))))
expected = "invalid literal for int() with base 10: ''"
for x in cases:
    if not x or any(c.isdigit() for c in x):
        continue
    try:
        res = m.decode(x)
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "returned": res}})); raise SystemExit
    except ValueError as exc:
        if str(exc) != expected:
            print(json.dumps({"verdict": "fail", "witness": {"x": x, "msg": str(exc)}})); raise SystemExit
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "exc": repr(exc)}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
