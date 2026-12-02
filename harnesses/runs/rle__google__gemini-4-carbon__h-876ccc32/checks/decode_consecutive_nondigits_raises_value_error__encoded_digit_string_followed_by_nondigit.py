import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
candidates = [
    (rle.encode("5"), "a"),
    (rle.encode("a5"), "b"),
    ("", "a"),
    ("1a", "b"),
    ("3x2y", "-"),
]
for _ in range(200):
    raw = "".join(rng.choice("abc012") for _ in range(rng.randint(0, 8)))
    candidates.append((rle.encode(raw), rng.choice("xyz- ")))
for x0, x1 in candidates:
    try:
        got = rle.decode(x0 + x1)
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1, "decoded": got}}))
        raise SystemExit(0)
    except ValueError:
        pass
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))