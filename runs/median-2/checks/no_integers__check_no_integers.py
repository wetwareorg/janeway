import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
inputs = ["", " ", "\n\t\r", "+", "-", ".", ".5", "+-1", "--2", "foo", "NaN", "inf", "\x00", "\u00e9\u2603", "a 123"]
chars = " \t\nabcXYZ!@#$%^&*()_=[];',./<>?`~"
for _ in range(200):
    s = "".join(rng.choice(chars) for _ in range(rng.randint(0, 40)))
    inputs.append(s)
for inp in inputs:
    r = subprocess.run(["./prog"], input=inp.encode("utf-8"), capture_output=True)
    if r.stdout != b"" or r.stderr != b"median: no input\n" or r.returncode != 1:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "out": r.stdout.decode("latin1"), "err": r.stderr.decode("latin1"), "rc": r.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(inputs)}))
