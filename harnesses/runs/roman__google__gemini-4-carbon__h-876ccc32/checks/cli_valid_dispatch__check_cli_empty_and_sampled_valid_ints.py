import json, os, random, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "roman.py")
if not os.path.isfile(script):
    raise FileNotFoundError(script)
def oracle(n):
    pairs = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    out = []
    for v, s in pairs:
        q, n = divmod(n, v)
        out.append(s * q)
    return "".join(out)
p0 = subprocess.run([sys.executable, script], capture_output=True, text=True)
if p0.returncode != 0 or p0.stdout != "":
    print(json.dumps({"verdict": "fail", "witness": {"args": [], "rc": p0.returncode, "stdout": p0.stdout}}))
    raise SystemExit(0)
rng = random.Random(0)
nums = [1, 2, 4, 9, 40, 90, 400, 900, 1994, 3998, 3999] + [rng.randint(1, 3999) for _ in range(200)]
for n in nums:
    p = subprocess.run([sys.executable, script, str(n)], capture_output=True, text=True)
    exp = oracle(n) + "\n"
    if p.returncode != 0 or p.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": {"n": n, "rc": p.returncode, "stdout": p.stdout, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 1 + len(nums)}))
