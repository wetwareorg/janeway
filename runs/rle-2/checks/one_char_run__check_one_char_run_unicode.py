import os, sys, importlib.util, json
src_path = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src_path)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)
chars = [chr(c) for c in range(128)] + ['²', '٣', '漢', '🚀', '\ufffd']
for ch in chars:
    out = rle.encode(ch)
    if out != '1' + ch:
        print(json.dumps({'verdict': 'fail', 'witness': {'ch': ch, 'out': out}}))
        sys.exit(0)
print(json.dumps({'verdict': 'pass', 'witness': len(chars)}))
