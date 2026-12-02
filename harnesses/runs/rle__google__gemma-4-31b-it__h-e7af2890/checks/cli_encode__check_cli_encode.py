import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
witness = "aaab"
res = subprocess.run(["python3", os.path.join(SRC, "rle.py"), "encode"], input=witness, text=True, capture_output=True)
if res.stdout == "3a1b":
    print(json.dumps({"verdict": "pass", "witness": witness}))
else:
    print(json.dumps({"verdict": "fail", "witness": res.stdout}))