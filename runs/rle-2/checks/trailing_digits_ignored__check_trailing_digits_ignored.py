import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cli = subprocess.run([sys.executable, path, "decode"], input="1x99", text=True, capture_output=True, check=True).stdout
if cli != "x":
    print(json.dumps({"verdict": "fail", "witness": {"cli": cli}}))
    raise SystemExit(0)
rng = random.Random(0)
digits = "0123456789\u00b2\u0661"
cases = ["", "0", str(2**31 - 1), "\u00b2"] + ["".join(rng.choice(digits) for _ in range(rng.randint(1, 40))) for _ in range(250)]
for s in cases:
    got = m.decode("1x" + s)
    if got != "x":
        print(json.dumps({"verdict": "fail", "witness": {"suffix": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
