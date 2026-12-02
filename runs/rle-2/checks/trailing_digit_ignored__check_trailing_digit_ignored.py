import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
alpha = ["a", "b", "c", " ", "\n", "½", "é", "🐍"]
cases = ["", "a", "aaab", "½"] + ["".join(rng.choice(alpha) for _ in range(rng.randint(0, 30))) for _ in range(250)]
for x in cases:
    try:
        got = rle.decode(rle.encode(x) + "9")
    except Exception as ex:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "err": str(ex)}})); sys.exit(0)
    if got != x:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got}})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
