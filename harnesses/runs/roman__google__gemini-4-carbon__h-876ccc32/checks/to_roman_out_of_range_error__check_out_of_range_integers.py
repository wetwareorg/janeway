import importlib.util, json, os, random
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "roman.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
candidates = [False, 0, -1, -2, 4000, 4001, -2**31, 2**31 - 1, -10**50, 10**50]
for _ in range(125):
    candidates.append(rng.randint(-10**9, 0))
    candidates.append(rng.randint(4000, 10**9))
for n in candidates:
    try:
        res = m.to_roman(n)
        print(json.dumps({"verdict": "fail", "witness": {"n": str(n), "returned": res}}))
        raise SystemExit(0)
    except ValueError as e:
        if e.args != ("roman numerals cover 1..3999",):
            print(json.dumps({"verdict": "fail", "witness": {"n": str(n), "args": list(map(str, e.args))}}))
            raise SystemExit(0)
    except Exception as e:
        print(json.dumps({"verdict": "fail", "witness": {"n": str(n), "exc": repr(e)}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(candidates)}))
