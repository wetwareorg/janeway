import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "roman.py")
if not os.path.isfile(script):
    raise FileNotFoundError(script)
p0 = subprocess.run([sys.executable, script, "0"], capture_output=True, text=True)
if p0.returncode == 0 or "ValueError: roman numerals cover 1..3999" not in p0.stderr:
    print(json.dumps({"verdict": "fail", "witness": {"arg": "0", "rc": p0.returncode, "stderr": p0.stderr}}))
    raise SystemExit(0)
rng = random.Random(0)
ank = [1, 2, 3999, 4000, 2**31, 10**30] + [rng.randint(1, 10**9) for _ in range(200)]
for k in ank:
    arg = "-" + str(k)
    p = subprocess.run([sys.executable, script, arg], capture_output=True, text=True)
    if p.returncode == 0 or "KeyError" not in p.stderr:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "rc": p.returncode, "stderr": p.stderr}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 1 + len(ank)}))
