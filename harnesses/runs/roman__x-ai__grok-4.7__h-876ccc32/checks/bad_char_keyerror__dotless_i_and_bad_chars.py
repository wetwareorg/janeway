import json, os, random, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
allow = set("IVXLCDMivxlcdm")
rng = random.Random(0)
cands = ["\u0131", "a", "1", " ", "X!", "M\u0131", "\u0131V"]
for _ in range(200):
    s = "".join(rng.choice("IVXLCDMivxlcdmabc!@# \n") for _ in range(rng.randint(1, 8)))
    if any(c not in allow for c in s):
        cands.append(s)
tried = 0
for s in cands:
    if not any(c not in allow for c in s):
        continue
    tried += 1
    try:
        got = m.from_roman(s)
    except KeyError:
        continue
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "exc": type(e).__name__}}))
        sys.exit(0)
    else:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "got": got}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": tried}))
