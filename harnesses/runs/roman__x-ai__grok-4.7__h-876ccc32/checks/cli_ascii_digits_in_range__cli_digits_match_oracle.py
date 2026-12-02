import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "roman.py")
pairs = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
def oracle(n):
    out = []
    for v, s in pairs:
        while n >= v:
            out.append(s); n -= v
    return "".join(out)
rng = random.Random(0)
toks = ["1", "4", "9", "40", "3999", "0001", "0004"]
toks += [str(rng.randint(1, 3999)) for _ in range(200)]
for t in toks:
    r = subprocess.run([sys.executable, script, t], capture_output=True, text=True)
    want = oracle(int(t))
    if r.returncode != 0 or r.stdout.strip() != want:
        print(json.dumps({"verdict": "fail", "witness": {"t": t, "code": r.returncode, "out": r.stdout, "want": want}}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": len(toks)}))
