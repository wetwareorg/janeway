import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
ws_chars = [" ", "\t", "\n", "\r", "\v", "\f"]
cases = ["", " ", "\n", "\t\r\n\v\f", "\u00a0", "\u2003"]
for _ in range(200):
    cases.append("".join(rng.choice(ws_chars) for _ in range(rng.randint(0, 50))))
for s in cases:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    if p.stdout != b"" or p.stderr != b"median: no input\n" or p.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "rc": p.returncode, "out": p.stdout.decode("utf-8", "replace"), "err": p.stderr.decode("utf-8", "replace")}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))