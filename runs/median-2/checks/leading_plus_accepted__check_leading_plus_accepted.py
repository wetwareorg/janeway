import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
rng = random.Random(0)
vals = [1, 2, 9, 10, 2**31 - 2, 2**31 - 1] + [rng.randint(1, 2**31 - 1) for _ in range(250)]
for x in vals:
    p1 = subprocess.run(["./prog"], input=f"+{x}".encode(), capture_output=True)
    p2 = subprocess.run(["./prog"], input=f"{x}".encode(), capture_output=True)
    if p1.returncode != 0 or p1.stdout != p2.stdout or p1.stdout.decode() != f"{x}\n":
        print(json.dumps({"verdict": "fail", "witness": {"x": x, "plus": p1.stdout.decode(), "plain": p2.stdout.decode()}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(vals)}))
