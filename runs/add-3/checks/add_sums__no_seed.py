import json, os, sys
sys.path.insert(0, os.environ["JANEWAY_SRC"])
from add import add
assert "JANEWAY_SEED" not in os.environ
print(json.dumps({"verdict": "pass" if add(2, -3) == -1 else "fail", "witness": [2, -3]}))
