import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cases = [("", 1), ("a", 1), ("a b c", 1), ("hello world", 10), ("x"*80, 5), ("\u00e9 \u4e16", 2)]
for i in range(200):
    t = "".join(rng.choice("ab \n\t") for _ in range(rng.randint(0, 25)))
    cases.append((t, rng.randint(1, 30)))
n = 0
for t, w in cases:
    n += 1
    lines = m.wrap(t, w)
    filled = m.fill(t, w)
    if filled != "\n".join(lines) or filled.endswith("\n"):
        print(json.dumps({"verdict": "fail", "witness": {"text": t, "width": w, "fill": filled, "lines": lines}}))
        raise SystemExit
print(json.dumps({"verdict": "pass", "witness": n}))
