import json, os, subprocess, sys, importlib.util
SRC = os.environ["JANEWAY_SRC"]
path = os.path.join(SRC, "rle.py")
spec = importlib.util.spec_from_file_location("m", path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
pairs = [("decode", "3a1b"), ("Decode", "10a"), ("foo", "0a"), ("", "01a"), ("encode ", "2b"), ("decode", "1\r"), ("DECODE", "2\n")]
for mode, s in pairs:
    try:
        want = m.decode(s)
    except ValueError:
        continue
    p = subprocess.run([sys.executable, path, mode], input=s.encode("latin1"), capture_output=True)
    got = p.stdout.decode("latin1")
    if got != want:
        print(json.dumps({"verdict": "fail", "witness": {"mode": mode, "s": s, "got": got, "want": want, "code": p.returncode}}))
        break
else:
    print(json.dumps({"verdict": "pass", "witness": {"tried": len(pairs)}}))
