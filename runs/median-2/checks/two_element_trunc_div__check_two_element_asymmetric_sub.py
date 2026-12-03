import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
pairs = [(-2**31, 0), (-2**31, -1), (-1, 2**31 - 1), (2**31 - 1, 0), (0, 2**31 - 1), (-5, 4), (4, -5)]
for a, b in pairs:
    if not (-2**31 <= a - b <= 2**31 - 1 and -2**31 <= a + b <= 2**31 - 1):
        continue
    res = subprocess.run(["./prog"], input=f"{a} {b}".encode("utf-8"), capture_output=True)
    out = res.stdout.decode("utf-8", "replace")
    exp = f"{int((a + b) / 2)}\n"
    if out != exp:
        print(json.dumps({"verdict": "fail", "witness": {"x0": a, "x1": b, "stdout": out, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(pairs)}))
