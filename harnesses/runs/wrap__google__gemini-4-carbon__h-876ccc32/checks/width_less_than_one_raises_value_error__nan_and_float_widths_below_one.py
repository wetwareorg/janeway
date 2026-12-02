import json, os, random, importlib.util, math
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "wrap.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
widths = [0, -1, -2**31, False, 0.0, 0.5, 0.9999999999999999, -0.0001, float("-inf")] + [-rng.randint(1, 10**6) for _ in range(100)] + [rng.uniform(-100, 0.999999) for _ in range(100)]
texts = ["", "a", "hello world", "\u2603 \u03b1\u03b2"]
tried = 0
for w in widths:
    for t in texts:
        tried += 1
        for fn_name, fn in [("wrap", m.wrap), ("fill", m.fill)]:
            try:
                res = fn(t, w)
                print(json.dumps({"verdict": "fail", "witness": {"fn": fn_name, "text": t, "width": w, "returned": res}})); raise SystemExit
            except ValueError as e:
                if str(e) != "width must be positive":
                    print(json.dumps({"verdict": "fail", "witness": {"fn": fn_name, "text": t, "width": w, "msg": str(e)}})); raise SystemExit
            except Exception as e:
                print(json.dumps({"verdict": "fail", "witness": {"fn": fn_name, "text": t, "width": w, "exc": type(e).__name__}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))