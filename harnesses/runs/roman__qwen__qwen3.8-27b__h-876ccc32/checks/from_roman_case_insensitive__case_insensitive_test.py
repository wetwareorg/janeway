import json, os, importlib.util, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
valid = ["I","V","X","L","C","D","M","IV","IX","XL","XC","CD","CM","MCMXCIV","MMMCMXCIX"]
rng = random.Random(0)
for s in valid:
    mixed = ''.join(rng.choice([c.lower(), c.upper()]) for c in s)
    try:
        a = m.from_roman(mixed)
        b = m.from_roman(s.upper())
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"s": mixed, "error": str(e)}}))
        break
    if a != b:
        print(json.dumps({"verdict": "fail", "witness": {"s": mixed, "upper": s.upper(), "a": a, "b": b}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": "tested 15 mixed-case strings"}))