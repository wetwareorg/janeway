import json, os, random, subprocess
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "intervals.js")
assert os.path.isfile(script)
rng = random.Random(0)
for cmd in [["node", script], ["node", script, ""]]:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or r.stdout != "[]\n":
        print(json.dumps({"verdict": "fail", "witness": {"cmd": cmd[2:], "rc": r.returncode, "stdout": r.stdout}}))
        raise SystemExit(0)
json_args = [
    "[]", " [[1,3],[2,6],[8,10]] ", "[[-0,0]]", "[[-2147483648,2147483647]]",
    "[[1.5,2.5],[2.0,4.0]]", "[[5,1],[3,2]]"
]
for _ in range(40):
    n = rng.randint(0, 10)
    json_args.append(json.dumps([[rng.randint(-50, 50), rng.randint(-50, 50)] for _ in range(n)]))
oracle_js = "const p=require('path'),{merge}=require(p.join(process.env.JANEWAY_SRC,'intervals.js'));console.log(JSON.stringify(JSON.parse(process.argv[1]).map(s=>JSON.stringify(merge(JSON.parse(s)))+'\\n')));"
expected = json.loads(subprocess.run(["node", "-e", oracle_js, json.dumps(json_args)], check=True, capture_output=True, text=True).stdout)
for arg, exp in zip(json_args, expected):
    r = subprocess.run(["node", script, arg], capture_output=True, text=True)
    if r.returncode != 0 or r.stdout != exp:
        print(json.dumps({"verdict": "fail", "witness": {"arg": arg, "rc": r.returncode, "got": r.stdout, "exp": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(json_args) + 2}))
