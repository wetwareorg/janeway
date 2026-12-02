import importlib, json, subprocess, sys, tempfile
sys.path.insert(0, sys.getenv("JANEWAY_SRC"))
rle = importlib.import_module("rle")
test_input = "3a1b"
with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
    f.write(test_input)
    temp_file = f.name
result = subprocess.run([sys.executable, sys.getenv("JANEWAY_SRC") + "/rle.py", "decode"], stdin=open(temp_file), capture_output=True, text=True)
expected = rle.decode(test_input)
print(json.dumps({"verdict": "pass" if result.stdout == expected else "fail", "witness": test_input}))