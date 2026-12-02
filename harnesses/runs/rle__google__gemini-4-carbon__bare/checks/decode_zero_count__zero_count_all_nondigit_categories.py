import os, sys, json, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

candidates = [chr(cp) for cp in list(range(256)) + [0x0301, 0x200B, 0xD800, 0xDFFF, 0xFFFD, 0x00BD, 0x2160, 0x1F600] if not chr(cp).isdigit()]

for ch in candidates:
    try:
        res = rle.decode('0' + ch)
        if res != '':
            print(json.dumps({'verdict': 'fail', 'witness': {'ord': ord(ch), 'got': res}}))
            sys.exit(0)
    except Exception as e:
        print(json.dumps({'verdict': 'fail', 'witness': {'ord': ord(ch), 'error': repr(e)}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'tested': len(candidates)}}))
