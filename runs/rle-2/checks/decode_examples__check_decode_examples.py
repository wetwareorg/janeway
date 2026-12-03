import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cases = [("", ""), ("3a1b", "aaab"), ("10a", "aaaaaaaaaa")]
for inp, exp in cases:
    got = m.decode(inp)
    cli = subprocess.run([sys.executable, path, "decode"], input=inp, text=True, capture_output=True, check=True).stdout
    if got != exp or cli != exp:
        print(json.dumps({"verdict": "fail", "witness": {"input": inp, "got": got, "cli": cli, "expected": exp}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(cases)}))
