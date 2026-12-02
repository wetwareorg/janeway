import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
alphabet = ["a", "b", "0", "1", "\n", "\0", "²", "😀"]
pairs = [("a", "b"), ("0", "1"), ("\0", "\n"), ("aaa", "bbb"), ("111", "222")]
for _ in range(250):
    x0 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    x1 = "".join(rng.choice(alphabet) for _ in range(rng.randint(1, 20)))
    if x0[-1] != x1[0]:
        pairs.append((x0, x1))
for x0, x1 in pairs:
    lhs = rle.encode(x0 + x1)
    rhs = rle.encode(x0) + rle.encode(x1)
    if lhs != rhs:
        print(json.dumps({"verdict": "fail", "witness": [x0, x1, lhs, rhs]}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))