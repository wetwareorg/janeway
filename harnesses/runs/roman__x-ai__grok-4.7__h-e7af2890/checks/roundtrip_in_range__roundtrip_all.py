import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
fail = None
for n in list(range(1, 4000)) + [rng.randint(1, 3999) for _ in range(50)]:
    back = m.from_roman(m.to_roman(n))
    if back != n:
        fail = {"n": n, "roman": m.to_roman(n), "back": back}
        break
if fail:
    print(json.dumps({"verdict": "fail", "witness": fail}))
else:
    print(json.dumps({"verdict": "pass", "witness": 4049}))
