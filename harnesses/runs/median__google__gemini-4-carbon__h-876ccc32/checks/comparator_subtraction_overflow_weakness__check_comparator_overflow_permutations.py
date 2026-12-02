import itertools, json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
subprocess.run(["gcc", "-O2", "-o", "prog", os.path.join(SRC, "median.c")], check=True)
found = None
for triple in [(-2000000000, 2000000000, 0), (-2147483648, 2147483647, 0)]:
    for perm in itertools.permutations(triple):
        s = " ".join(map(str, perm)) + "\n"
        p = subprocess.run(["./prog"], input=s.encode(), capture_output=True)
        if p.stdout != b"0\n":
            found = {"perm": list(perm), "got": p.stdout.decode("utf-8", "replace")}
            break
    if found:
        break
if not found:
    print(json.dumps({"verdict": "fail", "witness": "all 3-element permutations of extremes still output 0\\n"}))
    raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": found}))