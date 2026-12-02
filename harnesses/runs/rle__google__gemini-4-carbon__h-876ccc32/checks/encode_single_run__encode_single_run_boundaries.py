import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
chars = ["a", "0", "9", "\0", "\n", "²", "😀", " "]
pairs = [(c, n) for c in chars for n in (1, 2, 9, 10, 99, 100, 1000)]
for _ in range(200):
    pairs.append((chr(rng.choice([0, 10, 48, 65, 178, 955, 128512])), rng.randint(1, 500)))
for ch, k in pairs:
    got = rle.encode(ch * k)
    exp = f"{k}{ch}"
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": {"ch": ch, "k": k, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))