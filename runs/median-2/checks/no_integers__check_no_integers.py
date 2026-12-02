import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
inputs = ["", " ", "\n\t\r", "abc", "+", "-", "+a", "-b", ".5", ",1", "\x00123", "é 10"]
for _ in range(200):
    s = "".join(rng.choice([" ", "\n", "\t", "a", "z", ",", ".", "!", "@"]) for _ in range(rng.randint(1, 30)))
    inputs.append(s)
for inp in inputs:
    p = subprocess.run(["./prog"], input=inp.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out, err, rc = p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace"), p.returncode
    if rc != 1 or err != "median: no input\n" or out != "":
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "rc": rc, "out": out, "err": err}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
