import os, sys, json, importlib.util
src = os.path.join(os.environ['JANEWAY_SRC'], 'rle.py')
spec = importlib.util.spec_from_file_location('rle', src)
rle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rle)

# Unicode digits that are isdigit() == True, e.g. SUPERSCRIPT TWO '\u00b2' followed by 'a'
# encode('\u00b2a') -> '1\u00b21a'
# decode('1\u00b21a') -> n becomes '1\u00b21', then on 'a' calls int('1\u00b21') -> ValueError!
test_inputs = ['\u00b2a', '\u00b3x', '\u2460a']
for s in test_inputs:
    assert any(ch.isdigit() for ch in s)
    try:
        enc = rle.encode(s)
        dec = rle.decode(enc)
    except Exception as exc:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'encoded': enc, 'exception': type(exc).__name__ + ': ' + str(exc)}}))
        sys.exit(0)
    if dec == s:
        print(json.dumps({'verdict': 'fail', 'witness': {'input': s, 'decoded': dec}}))
        sys.exit(0)

print(json.dumps({'verdict': 'pass', 'witness': test_inputs}))
