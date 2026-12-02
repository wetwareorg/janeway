import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "roman.py")
msg = "roman numerals cover 1..3999"
rng = random.Random(0)
toks = ["0", "4000", "4001", "0000", "999999999999"]
for _ in range(200):
    toks.append(str(rng.choice([rng.randint(0, 0), rng.randint(4000, 10**9)])))
for t in toks:
    r = subprocess.run([sys.executable, script, t], capture_output=True, text=True)
    if r.returncode == 0 or msg not in r.stderr:
        print(json.dumps({"verdict": "fail", "witness": {"t": t, "code": r.returncode, "err": r.stderr[-200:]}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(toks)}))
