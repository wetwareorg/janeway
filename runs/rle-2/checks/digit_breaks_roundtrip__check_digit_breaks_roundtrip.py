import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
if rle.encode("a") != "1a":
    raise RuntimeError("broken encode sanity")
rng = random.Random(0)
chars = list("0129ab") + ["²", "٣", "０"]
cases = ["0", "1", "9", "0a", "1a", "a0", "a1", "00", "11", "10", "²", "٣", "０", "0"*10]
for _ in range(500):
    s = "".join(rng.choice(chars) for _ in range(rng.randint(1, 15)))
    if any(c.isdigit() for c in s):
        cases.append(s)
for x in cases:
    enc = rle.encode(x)
    try:
        dec = rle.decode(enc)
    except Exception:
        continue
    if dec == x:
        print(json.dumps({"verdict": "fail", "witness": x})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
