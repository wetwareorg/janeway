import json, os, random, re, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
def scan_prefix(s):
    pos = 0
    toks = []
    pat = re.compile(r"[ \t\n\r\f\v]*([+-]?[0-9]+)")
    while True:
        m = pat.match(s, pos)
        if not m:
            break
        toks.append(m.group(1))
        pos = m.end()
    return " ".join(toks)
cases = ["1", "2.9 100", "1,2", "1 - 99", "1 + 99", "0x10 50", "5 10 --20 30", "+3 -7xyz 999", "007\u2603 100", "-2147483648! 5"]
stoppers = [".9 100", ",500", " - 999", " + 999", "xyz 123", " \u0661 88", " --4 77", ""]
for _ in range(210):
    k = rng.randint(1, 25)
    head = " ".join(str(rng.randint(-10**8, 10**8)) for _ in range(k))
    cases.append(head + rng.choice(stoppers))
for s in cases:
    pref = scan_prefix(s)
    if not pref:
        continue
    r1 = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    r2 = subprocess.run(["./prog"], input=pref.encode("utf-8"), capture_output=True)
    if r1.stdout != r2.stdout or r1.returncode != 0 or r1.stdout == b"":
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "prefix": pref, "out1": r1.stdout.decode(), "out2": r2.stdout.decode(), "rc": r1.returncode}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
