import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
script = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", script)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

samples = ["2\r", "1\r1\n", "", "3a1b", "0a", "10b", "1\u2603", "99"]
for x0 in samples:
    try:
        exp = m.decode(x0)
    except ValueError:
        continue
    for mode in ("Encode", "decode"):
        res = subprocess.run([sys.executable, script, mode], input=x0.encode("utf-8"), capture_output=True)
        if res.returncode != 0:
            print(json.dumps({"verdict": "fail", "witness": {"mode": mode, "x0": x0, "rc": res.returncode}}))
            raise SystemExit(0)
        got = res.stdout.decode("utf-8")
        if got != exp:
            print(json.dumps({"verdict": "fail", "witness": {"mode": mode, "x0": x0, "stdout": got, "decode": exp}}))
            raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(samples)}))
