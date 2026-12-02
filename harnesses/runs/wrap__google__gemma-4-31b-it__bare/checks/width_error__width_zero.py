import importlib.util
import os
import json

src_path = os.environ.get('JANEWAY_SRC', '.')
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_path, 'wrap.py'))
wrap_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrap_mod)

try:
    wrap_mod.wrap('test', 0)
    print(json.dumps({'verdict': 'fail', 'witness': 0}))
except ValueError:
    print(json.dumps({'verdict': 'pass', 'witness': 0}))
except Exception as e:
    print(json.dumps({'verdict': 'fail', 'witness': str(e)}))