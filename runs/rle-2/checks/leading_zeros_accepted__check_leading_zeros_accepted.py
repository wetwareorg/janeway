import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
pool = "abcXYZ \n\t🐍½"
cases = ["", "a", "bbbbbbbbb"] + ["".join(rng.choice(pool) for _ in range(rng.randint(1, 25))) for _ in range(250)]
for s in cases:
    res = m.decode("00" + m.encode(s))
    if res != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": res}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
