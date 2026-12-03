import json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
if not os.path.isfile(script):
    raise FileNotFoundError(script)
modes = [["decode"], [""], ["--help"], ["ENCODE"], ["x", "encode"]]
payloads = ["", "0", "1234567890", "\u00b2", "\u0661\u0662"]
tried = 0
for argv in modes:
    for t in payloads:
        tried += 1
        p = subprocess.run([sys.executable, script] + argv, input=t.encode("utf-8"), capture_output=True)
        out = p.stdout.decode("utf-8", errors="replace")
        if p.returncode != 0 or out != "":
            print(json.dumps({"verdict": "fail", "witness": {"argv": argv, "text": t, "rc": p.returncode, "out": out}})); raise SystemExit
print(json.dumps({"verdict": "pass", "witness": tried}))
