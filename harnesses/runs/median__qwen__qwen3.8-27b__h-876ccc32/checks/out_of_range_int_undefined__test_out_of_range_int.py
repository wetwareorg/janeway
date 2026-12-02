import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
src_path = os.path.join(SRC, "median.c")
if not os.path.exists(src_path):
    sys.exit(1)
subprocess.run(["gcc", "-O2", "-o", "median", src_path], check=True)
# 99999999999 exceeds INT_MAX (2147483647)
r = subprocess.run(["./median"], input="99999999999", capture_output=True, text=True)
if r.returncode == 0:
    # It 'succeeded' - check if the value is sensible
    got = r.stdout.strip()
    # The true value 99999999999 cannot be represented in int
    # If it printed something, it's either clamped or wrapped - either way it's wrong
    if got != "99999999999":
        print(json.dumps({"verdict": "fail", "witness": f"input='99999999999', got={got} (not the true value)"}))
        sys.exit(0)
else:
    print(json.dumps({"verdict": "fail", "witness": f"input='99999999999', exit={r.returncode}, stderr={repr(r.stderr)}"}))
    sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": "out-of-range input handled"}))