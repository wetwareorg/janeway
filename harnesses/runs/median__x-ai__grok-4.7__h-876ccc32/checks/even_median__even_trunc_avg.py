import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc","-O2","-o","prog",os.path.join(SRC,"median.c")], check=True)
rng = random.Random(0)

def tdiv(a):
    q = abs(a) // 2
    return q if a >= 0 else -q

def cases():
    yield [-3, -2]
    yield [-1, 0]
    yield [-5, -4, -1, 0]
    yield [-1000000, -1000000]
    yield [1000000, 1000000]
    for _ in range(200):
        n = rng.randrange(2, 16, 2)
        yield [rng.randint(-1000000, 1000000) for _ in range(n)]
tried = 0
for xs in cases():
    tried += 1
    ys = sorted(xs)
    mid = tdiv(ys[len(ys) // 2 - 1] + ys[len(ys) // 2])
    s = " ".join(map(str, xs))
    p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
    if p.stdout.decode() != "%d\n" % mid:
        print(json.dumps({"verdict":"fail","witness":{"in":xs,"out":p.stdout.decode(),"exp":mid}}))
        raise SystemExit
print(json.dumps({"verdict":"pass","witness":tried}))
