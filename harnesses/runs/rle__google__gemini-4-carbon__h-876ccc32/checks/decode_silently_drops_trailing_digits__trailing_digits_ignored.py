import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
valids = ["", "1a", "3a2b", "0z", rle.encode("abc"), rle.encode("99")]
tails = ["", "0", "9", "12345", "9" * 6000]
pairs = [(v, t) for v in valids for t in tails]
for _ in range(220):
    s = "".join(rng.choice("abcde\n ") for _ in range(rng.randint(0, 15)))
    t = "".join(rng.choice("0123456789") for _ in range(rng.randint(0, 40)))
    pairs.append((rle.encode(s), t))
for x0, x1 in pairs:
    if rle.decode(x0 + x1) != rle.decode(x0):
        print(json.dumps({"verdict": "fail", "witness": [x0, x1[:20]]}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))