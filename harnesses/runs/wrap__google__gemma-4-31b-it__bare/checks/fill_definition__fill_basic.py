import importlib.util
import os
import json

src_path = os.environ.get('JANEWAY_SRC', '.')
spec = importlib.util.spec_from_file_location('wrap', os.path.join(src_path, 'wrap.py'))
wrap_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wrap_mod)

x0, x1 = 'hello world', 10
res_fill = wrap_mod.fill(x0, x1)
res_wrap = '\n'.join(wrap_mod.wrap(x0, x1))
if res_fill == res_wrap:
    print(json.dumps({'verdict': 'pass', 'witness': (x0, x1)}))
else:
    print(json.dumps({'verdict': 'fail', 'witness': (x0, x1)}))