import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)

def cases():
    yield [0]
    yield [-1000000, 0, 1000000]
    for n in range(1, 18, 2):
        yield list(range(-n // 2, n // 2 + 1))
    for _ in range(200):
        n = rng.randrange(1, 15, 2)
        yield [rng.randint(-1000000, 1000000) for _ in range(n)]
tried = 0
for xs in cases():
    tried += 1
    exp = "%d\n" % sorted(xs)[len(xs) // 2]
    s = " ".join(map(str, xs))
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    if p.stdout.decode() != exp:
        print(json.dumps({"verdict":"fail","witness":{"in":xs,"out":p.stdout.decode(),"exp":exp}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":tried}))
