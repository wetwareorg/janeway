import json, os, random, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
p = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
rng = random.Random(0)
heads, tails = "abc -+_\x00\n😀Ⅳ½", "abc01239 -😀²"
cases = ["a", " 1a", "-1a", "+1a", str(-2**31) + "a", "\x00", "\n2b", "Ⅳ1a", "½"]
for _ in range(220):
    cases.append(rng.choice(heads) + "".join(rng.choice(tails) for _ in range(rng.randint(0, 12))))
for s in cases:
    try:
        got = m.decode(s)
        print(json.dumps({"verdict": "fail", "witness": [s, got]})); sys.exit(0)
    except ValueError:
        pass
r = subprocess.run([sys.executable, p, "decode"], input="-1a", text=True, capture_output=True)
if r.returncode == 0 or "ValueError" not in r.stderr:
    print(json.dumps({"verdict": "fail", "witness": r.returncode})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases) + 1}))
