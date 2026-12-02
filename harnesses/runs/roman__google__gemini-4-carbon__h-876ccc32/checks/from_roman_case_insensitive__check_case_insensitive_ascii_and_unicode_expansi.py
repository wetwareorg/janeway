import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
allowed = set("IVXLCDM")
roman_chars = [chr(cp) for cp in range(0x110000) if len(chr(cp).upper()) >= 1 and set(chr(cp).upper()).issubset(allowed)]
rng = random.Random(0)
tests = [""] + [c for c in roman_chars] + [c + "M" for c in roman_chars] + ["M" + c for c in roman_chars]
for _ in range(250):
    s = "".join(rng.choice(roman_chars) for _ in range(rng.randint(1, 20)))
    tests.append(s)
for s in tests:
    try:
        r = m.from_roman(s)
        ru = m.from_roman(s.upper())
        rl = m.from_roman(s.lower())
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "cp": [hex(ord(c)) for c in s], "error": repr(e)}}))
        raise SystemExit(0)
    if not (r == ru == rl):
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "cp": [hex(ord(c)) for c in s], "r": r, "ru": ru, "rl": rl}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": {"tested": len(tests), "roman_chars": len(roman_chars)}}))
