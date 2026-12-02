import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
# 1073741824 = 2^30; sum = 2^31 = 2147483648 which overflows int32
# True median = (1073741824 + 1073741824) / 2 = 1073741824
r = subprocess.run(["./median"], input="1073741824 1073741824", capture_output=True, text=True)
got = r.stdout.strip()
if got != "1073741824":
    print(json.dumps({"verdict": "fail", "witness": f"input='1073741824 1073741824', expected=1073741824, got={got}"}))
    sys.exit(0)
# Also test with 4 elements where middle two sum overflows
r2 = subprocess.run(["./median"], input="0 1073741824 1073741824 2147483647", capture_output=True, text=True)
got2 = r2.stdout.strip()
if got2 != "1073741824":
    print(json.dumps({"verdict": "fail", "witness": f"input='0 1073741824 1073741824 2147483647', expected=1073741824, got={got2}"}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "sum-overflow cases produced correct medians"}))