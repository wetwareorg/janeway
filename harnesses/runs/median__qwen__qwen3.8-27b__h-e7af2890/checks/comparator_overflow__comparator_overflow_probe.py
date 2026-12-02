import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "median", os.path.join(SRC, "median.c")], check=True)
tests = [
    "-2147483648 2147483647 0",
    "2147483647 -2147483648 0",
    "0 -2147483648 2147483647",
    "-2147483648 2147483647 100",
    "100 -2147483648 2147483647",
    "-2147483648 2147483647 -1",
    "-1 -2147483648 2147483647",
]
for t in tests:
    r = subprocess.run(["./median"], input=t + "\n", capture_output=True, text=True)
    nums = sorted(int(x) for x in t.split())
    n = len(nums)
    true_med = nums[n // 2]
    got = r.stdout.strip()
    if got != str(true_med):
        print(json.dumps({"verdict": "pass", "witness": {"input": t, "expected": str(true_med), "got": got}}))
        sys.exit(0)
print(json.dumps({"verdict": "fail", "witness": f"tried {len(tests)} extreme odd-length inputs, all correct"}))
