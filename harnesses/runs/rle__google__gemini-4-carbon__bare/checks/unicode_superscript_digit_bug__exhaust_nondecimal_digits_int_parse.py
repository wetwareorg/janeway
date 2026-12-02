import os, sys, json, importlib.util
src_dir = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('rle', os.path.join(src_dir, 'rle.py'))
if spec is None:
    raise RuntimeError('Cannot load rle.py')
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

nondec_digits = [chr(cp) for cp in range(0x110000) if chr(cp).isdigit() and not chr(cp).isdecimal()]
nondigits = ['a', ' ', '\x00', '½', '-']

if not nondec_digits:
    raise RuntimeError('Expected non-decimal digits in Unicode')

for x0 in nondec_digits:
    for x1 in nondigits:
        enc = rle.encode(x0 + x1)
        raised_ve = False
        try:
            res = rle.decode(enc)
        except ValueError:
            raised_ve = True
        except Exception as e:
            print(json.dumps({'verdict': 'fail', 'witness': {'x0_ord': ord(x0), 'x1_ord': ord(x1), 'wrong_exc': repr(e)}}))
            sys.exit(0)
        if not raised_ve:
            print(json.dumps({'verdict': 'fail', 'witness': {'x0_ord': ord(x0), 'x0': x0, 'x1': x1, 'decoded': res}}))
            sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': {'nondec_digit_count': len(nondec_digits)}}))
