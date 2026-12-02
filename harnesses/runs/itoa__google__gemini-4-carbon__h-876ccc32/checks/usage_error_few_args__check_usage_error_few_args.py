import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
rng = random.Random(0)
cases = [[], [""], ["0"], ["10"], ["-2147483648"], ["2147483647"], ["--help"], ["πß"]]
for _ in range(200):
    cases.append(["".join(rng.choice("abc019- _é") for _ in range(rng.randint(0, 12)))])
for args in cases:
    res = subprocess.run(["./prog"] + args, capture_output=True, text=True)
    if res.returncode != 2 or res.stdout != "" or res.stderr != "usage: itoa BASE N...\n":
        print(json.dumps({"verdict": "fail", "witness": {"args": args, "rc": res.returncode, "out": res.stdout, "err": res.stderr}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
