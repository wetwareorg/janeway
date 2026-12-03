import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
cases = ["", " ", "\n\t\r", "abc", "-", "+", "--1", "+-2", ".5", ",1", "\u0661\u0662", "\uff11", "nan", "inf", "x 1 2"]
alpha = "abcdefghijklmnopqrstuvwxyz!@#$%^&*()_=[]{}|;:',.<>?/~` \t\n\u00e9\u2603"
for _ in range(200):
    s = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 25)))
    cases.append(s)
for idx, s in enumerate(cases):
    res = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    out, err, rc = res.stdout.decode("utf-8", "replace"), res.stderr.decode("utf-8", "replace"), res.returncode
    if err != "median: no input\n" or out != "" or rc != 1:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "stdout": out, "stderr": err, "rc": rc}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
