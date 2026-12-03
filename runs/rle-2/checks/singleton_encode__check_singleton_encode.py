import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
singles = ["a", "0", "1", "9", "\x00", "\n", "\u00b2", "\u0661", "\U0001f600"]
for _ in range(250):
    cp = rng.randint(0, 0x10FFFF)
    if not (0xD800 <= cp <= 0xDFFF):
        singles.append(chr(cp))
for s in singles:
    got = m.encode(s)
    if got != "1" + s:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(singles)}))
