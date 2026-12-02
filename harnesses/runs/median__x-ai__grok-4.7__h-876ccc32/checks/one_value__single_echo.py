import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)
vals = [0, 1, -1, -2147483648, 2147483647, 1000000, -1000000]
vals += [rng.randint(-2147483648, 2147483647) for _ in range(200)]
for v in vals:
    s = "  %d\n" % v
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    exp = ("%d\n" % v).encode()
    if p.stdout != exp:
        print(json.dumps({"verdict":"fail","witness":{"in":s,"out":p.stdout.decode()}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":len(vals)}))
