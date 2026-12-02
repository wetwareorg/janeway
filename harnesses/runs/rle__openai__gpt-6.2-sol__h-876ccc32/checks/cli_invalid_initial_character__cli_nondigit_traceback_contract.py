import json, os, pathlib, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC, 'rle.py').resolve(strict=True)
rng = random.Random(0)
cases = [('decode','a'),('','\x00'),('Encode','\r\n'),('encode ','🙂'),('decode','-2147483648'),('0','+2147483647'),('🙂','½'),('decode','a'+'9'*100000)]
modes = ['decode','ENCODE','encode ','','🙂','--help']
while len(cases) < 208:
    c = chr(rng.randrange(0x110000))
    if not c.isdigit() and not 0xd800 <= ord(c) <= 0xdfff:
        cases.append((rng.choice(modes),c+''.join(rng.choices('a0²🙂\n',k=rng.randrange(40)))))
want = [b"ValueError: invalid literal for int() with base 10: ''"]
for mode,s in cases:
    p = subprocess.run([sys.executable,'-I','-S','-X','utf8',str(script),mode],input=s.encode(),capture_output=True,timeout=2)
    last = p.stderr.splitlines()[-1:]
    if (p.returncode,p.stdout,last) != (1,b'',want):
        print(json.dumps({'verdict':'fail','witness':[mode,s[:100],len(s),p.returncode,repr(p.stdout[:80]),repr(last)[:200]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))