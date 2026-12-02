import json, os, random, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
cands = [0, -1, 4000, 4001, -2**31, 2**31 - 1, 10**18, -10**18]
cands += [rng.randint(-10**9, 0) for _ in range(30)]
cands += [rng.randint(4000, 10**9) for _ in range(30)]
fail = None
for n in cands:
    try:
        got = m.to_roman(n)
        fail = {"n": n, "got": got}
        break
    except ValueError as e:
        if str(e) != "roman numerals cover 1..3999":
            fail = {"n": n, "msg": str(e)}
            break
    except Exception as e:
        fail = {"n": n, "err": type(e).__name__}
        break
if fail:
    print(json.dumps({"verdict": "fail", "witness": fail}))
else:
    print(json.dumps({"verdict": "pass", "witness": len(cands)}))
