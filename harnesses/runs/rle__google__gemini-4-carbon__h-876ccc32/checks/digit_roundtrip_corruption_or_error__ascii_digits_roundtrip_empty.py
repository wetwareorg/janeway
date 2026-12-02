import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
cases = ["0", "9", "0123456789", "0" * 5000, "12" * 2500]
for _ in range(250):
    cases.append("".join(rng.choice("0123456789") for _ in range(rng.randint(1, 80))))
for x0 in cases:
    try:
        got = rle.decode(rle.encode(x0))
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"x0_len": len(x0), "exc": type(exc).__name__}}))
        raise SystemExit(0)
    if got != "" or got == x0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0[:20], "got": got[:20]}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))