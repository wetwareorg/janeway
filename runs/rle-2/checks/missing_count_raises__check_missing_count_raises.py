import importlib.util, json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
proc = subprocess.run([sys.executable, path, "decode"], input="a", text=True, capture_output=True)
if proc.returncode == 0:
    print(json.dumps({"verdict": "fail", "witness": "cli_did_not_fail_on_a"}))
    raise SystemExit(0)
rng = random.Random(0)
exp_msg = "invalid literal for int() with base 10: ''"
nondigits = [c for c in "abc-+ \t\n\x00\u2153\U0001f600" if not c.isdigit()]
cases = ["a", "-1a", "+1a", " 1a", "\x00", str(-2**31)] + [rng.choice(nondigits) + "".join(rng.choice("ab012") for _ in range(rng.randint(0, 10))) for _ in range(250)]
for s in cases:
    try:
        res = m.decode(s)
        print(json.dumps({"verdict": "fail", "witness": {"s": s, "returned": res}}))
        raise SystemExit(0)
    except ValueError as e:
        if str(e) != exp_msg:
            print(json.dumps({"verdict": "fail", "witness": {"s": s, "error": str(e)}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
