import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)
batches = [list(range(17)), list(range(-8, 9)), [1000000] * 17, [-1000000] * 17, [0] * 17]
for _ in range(200):
    batches.append([rng.randint(-1000000, 1000000) for _ in range(17)])
for xs in batches:
    exp = "%d\n" % sorted(xs)[8]
    p = subprocess.run(["./prog"], input=" ".join(map(str, xs)).encode(), capture_output=True)
    if p.stdout.decode() != exp or p.returncode != 0:
        print(json.dumps({"verdict":"fail","witness":{"xs":xs[:17],"out":p.stdout.decode(),"exp":exp}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":len(batches)}))
