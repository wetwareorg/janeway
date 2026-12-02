import json, os, random, string, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "itoa.c")], check=True)
rng = random.Random(0)
words = ["a", "z", "A", "Z", "inf", "INF", "nan", "NaN", "true", "false", "xFF", "b101", "α123", "é99"]
for _ in range(200):
    first = rng.choice(string.ascii_letters)
    rest = "".join(rng.choice(string.ascii_letters + string.digits + "-+_é") for _ in range(rng.randint(0, 15)))
    words.append(first + rest)
for w in words:
    b = str(rng.randint(2, 36))
    res = subprocess.run(["./prog", b, w], capture_output=True, text=True)
    if res.returncode != 0 or res.stdout != "0\n":
        print(json.dumps({"verdict": "fail", "witness": {"base": b, "arg": w, "rc": res.returncode, "out": res.stdout}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(words)}))
