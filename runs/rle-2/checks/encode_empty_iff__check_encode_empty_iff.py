import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

candidates = ["", "a", "\x00", " ", "\n", "1", "é", "🎉", "aa"]
rng = random.Random(0)
for _ in range(250):
    candidates.append("".join(chr(rng.randint(0, 500)) for _ in range(rng.randint(0, 15))))

for s in candidates:
    try:
        enc = m.encode(s)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "error": str(e)}}))
        raise SystemExit(0)
    if (enc == "") != (s == ""):
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": enc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
