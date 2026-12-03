import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-std=c17", "-O0", "-g", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
for s, want in [("+4 +6\n", "5\n"), ("  7  \n", "7\n"), ("2 2 2\n", "2\n")]:
    p = subprocess.run(["./prog"], input=s.encode("utf-8"), capture_output=True)
    got = p.stdout.decode("utf-8", "replace")
    if got != want:
        print(json.dumps({"verdict": "fail", "witness": {"input": s, "expected": want, "got": got}}))
        raise SystemExit(0)
p = subprocess.run(["./prog"], input=b"foo\n", capture_output=True)
if p.returncode != 1:
    print(json.dumps({"verdict": "fail", "witness": {"input": "foo\n", "rc": p.returncode}}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
