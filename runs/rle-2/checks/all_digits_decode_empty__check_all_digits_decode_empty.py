import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
rng = random.Random(0)
digits = [c for c in (list("0123456789") + ["²", "³", "¹", "⁰", "٣", "０", "७"]) if c.isdigit()]
cases = ["", "0", "9", str(2**31 - 1), "²", "²³¹", "٣७０"]
for _ in range(250):
    cases.append("".join(rng.choice(digits) for _ in range(rng.randint(0, 50))))
for x in cases:
    try:
        got = rle.decode(x)
    except Exception as ex:
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "err": str(ex)}})); sys.exit(0)
    if got != "":
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "got": got}})); sys.exit(0)
p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "decode"], input="12345²", text=True, capture_output=True)
if p.returncode != 0 or p.stdout != "":
    print(json.dumps({"verdict": "fail", "witness": [p.returncode, p.stdout]})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
