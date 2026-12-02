import os, sys, json, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

iix = roman.from_roman('IIX')
ixc = roman.from_roman('IXC')
iiix = roman.from_roman('IIIX')
if iix != 8 or ixc != 89 or iiix != 6:
    print(json.dumps({'verdict': 'fail', 'witness': {'IIX': iix, 'IXC': ixc, 'IIIX': iiix}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'IIX': iix, 'IXC': ixc, 'IIIX': iiix}}))
