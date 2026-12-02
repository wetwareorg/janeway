import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
chars = [chr(c) for c in [0, 9, 10, 13, 32, 65, 0x20AC, 0x1F600] if not chr(c).isdigit()]
pool = [chr(c) for c in range(0, 128) if not chr(c).isdigit()]
for _ in range(200):
    chars.append(rng.choice(pool))
tried = 0
for ch in chars:
    if len(ch) != 1 or ch.isdigit():
        continue
    tried += 1
    try:
        got = m.decode(ch)
    except Exception:
        continue
    print(json.dumps({"verdict": "fail", "witness": {"s": ch, "got": got}}))
    raise SystemExit
print(json.dumps({"verdict": "pass", "witness": {"tried": tried}}))
