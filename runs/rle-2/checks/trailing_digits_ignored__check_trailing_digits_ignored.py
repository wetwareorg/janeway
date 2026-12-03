import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

candidates = ["", "a", "ab", "1", "9", "2b", "²"]
rng = random.Random(0)
for _ in range(200):
    candidates.append("".join(rng.choice("abc019²é") for _ in range(rng.randint(0, 10))))

for s in candidates:
    try:
        got = m.decode(m.encode(s) + "9")
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": str(e)}}))
        raise SystemExit(0)
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded_plus_9": m.encode(s) + "9", "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
