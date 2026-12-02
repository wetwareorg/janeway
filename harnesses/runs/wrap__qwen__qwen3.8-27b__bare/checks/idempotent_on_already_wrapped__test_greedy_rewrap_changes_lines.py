import importlib.util, os, json

src_dir = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("wrap", os.path.join(src_dir, "wrap.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

text = "ab cd\ne f"
width = 7
original_lines = text.split("\n")
result = mod.wrap(text, width)

if result == original_lines:
    print(json.dumps({"verdict": "pass", "witness": {"text": text, "width": width, "result": result}}))
else:
    print(json.dumps({"verdict": "fail", "witness": {"text": text, "width": width, "original_lines": original_lines, "rewrapped_lines": result}}))
