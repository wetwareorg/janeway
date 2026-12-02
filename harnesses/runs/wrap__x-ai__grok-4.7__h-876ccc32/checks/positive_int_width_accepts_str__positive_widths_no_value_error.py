import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [("", 1), ("a", 1), ("a", 2**31-1), ("\u00e9\u00a0b", 2), ("x"*80, 1), ("a b\nc", 70)]
for i in range(200):
    t = "".join(rng.choice("abc \n\t\u4e16") for _ in range(rng.randint(0, 30)))
    cases.append((t, rng.choice([1, 2, 3, 70, rng.randint(1, 500)])))
n = 0
for t, w in cases:
    n += 1
    try:
        m.wrap(t, w)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "exc": type(e).__name__, "msg": str(e)}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
