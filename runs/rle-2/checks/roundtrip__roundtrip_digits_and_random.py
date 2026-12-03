import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

candidates = ["", "a", "1", "0", "1a", "a1", "111", "aaab", "²", "٠"]
rng = random.Random(0)
chars = "abc0129\n\t²٠é"
for _ in range(200):
    candidates.append("".join(rng.choice(chars) for _ in range(rng.randint(0, 12))))

for s in candidates:
    try:
        got = m.decode(m.encode(s))
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": str(e)}}))
        raise SystemExit(0)
    if got != s:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": m.encode(s), "decoded": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
