import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
def oracle_median(vals):
    s = sorted(vals)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) // 2 if (s[n // 2 - 1] + s[n // 2]) >= 0 else -((-s[n // 2 - 1] - s[n // 2]) // 2)
tests = [[2147483647, -2147483648], [2147483647, -2147483648, 0], [2147483647, -2147483648, 100, 200], [2147483647, -2147483648, 5, -5, 0]]
for vals in tests:
    inp = " ".join(str(v) for v in vals)
    r = subprocess.run(["./median"], input=inp, capture_output=True, text=True)
    got = r.stdout.strip()
    exp = str(oracle_median(vals))
    if got != exp:
        print(json.dumps({"verdict": "fail", "witness": f"input={inp}, expected={exp}, got={got}"}))
        sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": f"{len(tests)} overflow-triggering inputs produced correct medians"}))