import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
suffixes = ["abc", ".99", "e10", "+", "-", "+abc", "-xyz", "+999", "-999"]
for sfx in suffixes:
    p0 = subprocess.run(["./prog"], input=b"10", capture_output=True)
    p1 = subprocess.run(["./prog"], input=f"10 {sfx}".encode(), capture_output=True)
    if p1.stdout != p0.stdout or p1.stderr != b"" or p1.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": "10", "x1": sfx, "out_x0": p0.stdout.decode(), "out_combined": p1.stdout.decode()}}))
        raise SystemExit(0)
for _ in range(200):
    n = rng.randint(1, 20)
    xs = [rng.randint(-10000, 10000) for _ in range(n)]
    x0 = " ".join(map(str, xs))
    x1 = rng.choice("abcdefxyz.,!@#") + str(rng.randint(0, 999))
    p0 = subprocess.run(["./prog"], input=x0.encode(), capture_output=True)
    p1 = subprocess.run(["./prog"], input=f"{x0} {x1}".encode(), capture_output=True)
    if p1.stdout != p0.stdout or p1.stderr != b"" or p1.returncode != 0:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "x1": x1}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 200 + len(suffixes)}))