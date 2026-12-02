import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]
witness = "3a1b"
res = subprocess.run(["python3", os.path.join(SRC, "rle.py"), "decode"], input=witness, text=True, capture_output=True)
if res.stdout == "aaab":
    print(json.dumps({"verdict": "pass", "witness": witness}))
else:
    print(json.dumps({"verdict": "fail", "witness": res.stdout}))