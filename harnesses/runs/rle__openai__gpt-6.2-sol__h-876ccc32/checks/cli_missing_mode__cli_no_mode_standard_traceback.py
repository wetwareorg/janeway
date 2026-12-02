import json, os, pathlib, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC, 'rle.py').resolve(strict=True)
rng = random.Random(0)
cases = [b'',b'a',b'1a',b'-2147483648',b'2147483647','²🙂'.encode(),b'\xff',b'a'*100000]
cases += [rng.randbytes(rng.randrange(100)) for _ in range(200)]
for data in cases:
    p = subprocess.run([sys.executable,'-I','-S',str(script)],input=data,capture_output=True,timeout=2)
    last = p.stderr.splitlines()[-1:]
    if (p.returncode,p.stdout,last) != (1,b'',[b'IndexError: list index out of range']):
        print(json.dumps({'verdict':'fail','witness':{'input_hex':data[:50].hex(),'length':len(data),'status':p.returncode,'stdout':repr(p.stdout[:80]),'last':repr(last)[:200]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))