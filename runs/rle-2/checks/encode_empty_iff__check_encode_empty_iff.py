import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
chars = "ab09\x00\n\u03b1\U0001f600"
cases = ["", "a", "0", "\x00", "\n", "\u03b1", "\U0001f600", str(-2**31), str(2**31 - 1)]
for _ in range(250):
    cases.append("".join(rng.choice(chars) for _ in range(rng.randint(0, 20))))
for s in cases:
    res = m.encode(s)
    if (res == "") != (s == ""):
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "encoded": res}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
