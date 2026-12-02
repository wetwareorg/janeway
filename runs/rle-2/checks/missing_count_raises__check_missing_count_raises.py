import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("rle", os.path.join(SRC, "rle.py"))
rle = importlib.util.module_from_spec(spec); spec.loader.exec_module(rle)
caught = False
for x in ["a", "ab", " ", "½"]:
    if any(c.isdigit() for c in x): continue
    try:
        rle.decode(x)
    except ValueError:
        caught = True
    except Exception as ex:
        print(json.dumps({"verdict": "fail", "witness": str(type(ex))})); sys.exit(0)
if not caught:
    print(json.dumps({"verdict": "fail", "witness": "no ValueError raised"})); sys.exit(0)
p = subprocess.run([sys.executable, os.path.join(SRC, "rle.py"), "decode"], input="a", text=True, capture_output=True)
if p.returncode == 0:
    print(json.dumps({"verdict": "fail", "witness": "CLI decode('a') succeeded"})); sys.exit(0)
print(json.dumps({"verdict": "pass", "witness": 4}))
