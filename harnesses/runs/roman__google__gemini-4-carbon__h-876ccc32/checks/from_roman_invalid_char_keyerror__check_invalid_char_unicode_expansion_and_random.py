import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
allowed = set("IVXLCDM")
expanders = [chr(cp) for cp in range(0x110000) if len(chr(cp).upper()) > 1][:200]
rng = random.Random(0)
tests = [" ", "0", "-1", "A", "ivx!", "\u2160", "\u2170", "I\u00df", "\u00dfI"]
for e in expanders:
    for cand in (e, "I" + e, e + "I", e + "!"):
        if not (len(cand.upper()) == 0 or set(cand.upper()).issubset(allowed)):
            tests.append(cand)
for _ in range(250):
    s = "".join(chr(rng.randint(0, 0x2fff)) for _ in range(rng.randint(1, 12)))
    if not set(s.upper()).issubset(allowed):
        tests.append(s)
for s in tests:
    try:
        got = m.from_roman(s)
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "returned": got}}))
        raise SystemExit(0)
    except KeyError:
        pass
    except Exception as exc:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "cp": [hex(ord(c)) for c in s], "exc": repr(exc)}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(tests)}))
