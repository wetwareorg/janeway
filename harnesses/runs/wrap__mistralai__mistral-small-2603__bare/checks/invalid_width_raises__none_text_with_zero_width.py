import importlib.util
import json
import sys

spec = importlib.util.spec_from_file_location("wrap", "$JANEWAY_SRC/wrap.py")
wrap_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrap_module)

try:
    wrap_module.wrap(None, 0)
    print(json.dumps({"verdict": "pass", "witness": "No exception raised"}))
except ValueError as e:
    print(json.dumps({"verdict": "pass", "witness": f"ValueError raised: {e}"}))
except Exception as e:
    print(json.dumps({"verdict": "fail", "witness": f"AttributeError raised instead of ValueError: {type(e).__name__}"}))