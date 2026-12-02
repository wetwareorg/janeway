import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
for _ in range(300):
    n = rng.randint(0, 10)
    words = ["x" * rng.randint(1, 20) for _ in range(n)]
    text = " ".join(words)
    w = rng.randint(1, 30)
    expected = "\n".join(m.wrap(text, w))
    actual = m.fill(text, w)
    if actual != expected:
        print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": w, "expected": expected, "actual": actual}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "300 random cases"}))
