import importlib.util, json, os, subprocess, sys
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
target = m.decode("1a")
cli_target = subprocess.run([sys.executable, path, "decode"], input="1a", text=True, capture_output=True, check=True).stdout
if target != "a" or cli_target != "a":
    print(json.dumps({"verdict": "fail", "witness": {"target": target, "cli": cli_target}}))
    raise SystemExit(0)
alts = ["01a", "001a", "1a99", "0b1a"]
for x0 in alts:
    if x0 == "1a" or m.decode(x0) != target:
        print(json.dumps({"verdict": "fail", "witness": {"x0": x0, "got": m.decode(x0)}}))
        raise SystemExit(0)
print(json.dumps({"verdict": "pass", "witness": len(alts)}))
