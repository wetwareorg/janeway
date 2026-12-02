import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)
LO, HI = -2147483648, 2147483647
batches = [[0],[LO],[HI],[LO,HI],[LO,LO],[HI,HI],[1],[LO,0,HI]]
for _ in range(200):
    batches.append([rng.randint(LO, HI) for _ in range(rng.randint(1, 8))])
for xs in batches:
    s = " ".join(str(v) for v in xs)
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    if p.returncode != 0 or p.stderr != b"":
        print(json.dumps({"verdict":"fail","witness":{"in":s[:60],"rc":p.returncode,"err":p.stderr.decode()[:40]}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":len(batches)}))
