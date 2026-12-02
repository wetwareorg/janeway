import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
ws_chars = [" ", "\t", "\n", "\r", "\x0b", "\x0c", "\u00a0", "\u2003"]
inputs = ["", " ", "\n", "\t", "\r", "\x0b", "\x0c", "\u00a0", "\u2003"]
for _ in range(200):
    inputs.append("".join(rng.choice(ws_chars) for _ in range(rng.randint(1, 50))))
for inp in inputs:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.stderr.decode("utf-8", "replace")
    if p.returncode != 1 or err != "median: no input\n":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": p.returncode, "err": err}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
