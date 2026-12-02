import os, sys, json, random, importlib.util
src = os.environ['JANEWAY_SRC']
spec = importlib.util.spec_from_file_location('roman', os.path.join(src, 'roman.py'))
roman = importlib.util.module_from_spec(spec)
spec.loader.exec_module(roman)

rng = random.Random(42)
chars = 'ivxlcdmIVXLCDM'
for _ in range(2000):
    n = rng.randint(0, 25)
    s = ''.join(rng.choice(chars) for _ in range(n))
    a = roman.from_roman(s)
    b = roman.from_roman(s.lower())
    c = roman.from_roman(s.upper())
    if not (a == b == c):
        print(json.dumps({'verdict': 'fail', 'witness': {'s': s, 'a': a, 'b': b, 'c': c}}))
        sys.exit(0)

# Also test string with İ (U+0130): İ.lower() is 'i\u0307', while İ.upper() is 'İ'
# Wait: what about 'i\u0307'? No, claim says ASCII Roman numeral characters, check 'İ' just in case.
print(json.dumps({'verdict': 'pass', 'witness': '2000 random mixed-case ASCII strings matched'}))
