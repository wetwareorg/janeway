import json, os, importlib.util
SRC = os.environ["JANEWAY_SRC"]
spec = importlib.util.spec_from_file_location("m", os.path.join(SRC, "rle.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

s = "\u00b2a"
try:
    enc = m.encode(s)
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": s, "encode_error": repr(e)}}))
    raise SystemExit(0)

try:
    dec = m.decode(enc)
    print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": enc, "decoded": dec}}))
except ValueError:
    print(json.dumps({"verdict": "pass", "witness": {"input": s, "encoded": enc}}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": {"input": s, "encoded": enc, "decode_error": repr(e)}}))
