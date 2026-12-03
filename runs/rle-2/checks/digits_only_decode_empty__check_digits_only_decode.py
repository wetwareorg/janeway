import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
digits = [c for c in (chr(i) for i in range(0x10000)) if c.isdigit()]
cases = ["", "0", "9", "²", "٠", "9" * 5000]
for _ in range(250):
    cases.append("".join(rng.choice(digits) for _ in range(rng.randint(1, 30))))
for s in cases:
    res = m.decode(s)
    if res != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "got": res}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(cases)}))
