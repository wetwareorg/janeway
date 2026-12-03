import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# Check CLI decode mode works
cli = subprocess.run([sys.executable, path, "decode"], input="12345", text=True, capture_output=True, check=True).stdout
if cli != "":
    print(json.dumps({"verdict": "fail", "witness": {"cli": cli}}))
    raise SystemExit(0)
rng = random.Random(0)
digits = "0123456789\u00b2\u0661\u0967"
cases = ["", "0", "9", str(2**31 - 1), "\u00b2", "\u0661"] + ["".join(rng.choice(digits) for _ in range(rng.randint(1, 50))) for _ in range(250)]
for s in cases:
    got = m.decode(s)
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
