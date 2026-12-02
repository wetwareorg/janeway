import json, os, random, re, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
tails = [",99", ".99", "x10", " abc 999", " + abc", " - xyz", " ! 100"]
raw = ["0x10", "1,2,3", "1.9", "10 20 30 foo 40", "-5 + bar", "100 - baz"]
for _ in range(200):
    arr = [rng.randint(-1000000000, 1000000000) for _ in range(rng.randint(1, 35))]
    raw.append(" ".join(map(str, arr)) + rng.choice(tails))
for inp in raw:
    pos = 0
    while True:
        m = re.match(r"[ \t\n\r\x0b\x0c]*([+-]?\d+)", inp[pos:])
        if not m: break
        pos += m.end()
    pref = inp[:pos]
    o_full = subprocess.run(["./prog"], input=inp.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
    o_pref = subprocess.run(["./prog"], input=pref.encode(), stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
    if o_full != o_pref:
        print(json.dumps({"verdict": "fail", "witness": {"inp": inp, "pref": pref, "o_full": o_full.decode(), "o_pref": o_pref.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(raw)}))
