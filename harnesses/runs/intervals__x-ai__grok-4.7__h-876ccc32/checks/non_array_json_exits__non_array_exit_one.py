import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
js = os.path.join(SRC, "intervals.js")
r = subprocess.run(["node", "-e", "if(!require(process.argv[1]).merge) process.exit(2)", js])
if r.returncode != 0:
    raise SystemExit(r.returncode)
rng = random.Random(0)
vals = ["null", "true", "false", "0", "1", "-1", str(-2**31), str(2**31 - 1), '""', '"hi"', '{}', '{"a":1}']
for _ in range(200):
    k = rng.randrange(5)
    if k == 0:
        vals.append("null")
    elif k == 1:
        vals.append("true" if rng.randrange(2) else "false")
    elif k == 2:
        vals.append(str(rng.randint(-2**31, 2**31 - 1)))
    elif k == 3:
        vals.append(json.dumps("u" + str(rng.randrange(100)) + "\u2603"))
    else:
        vals.append(json.dumps({"k": rng.randrange(5)}))
for arg in vals:
    p = subprocess.run(["node", js, arg], capture_output=True, text=True)
    if p.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "code": p.returncode, "stdout": p.stdout.strip()}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": len(vals)}))
