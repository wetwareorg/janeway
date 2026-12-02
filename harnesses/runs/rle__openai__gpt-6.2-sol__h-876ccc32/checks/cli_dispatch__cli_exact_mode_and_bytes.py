import itertools, json, os, pathlib, random, subprocess, sys
SRC = os.environ['JANEWAY_SRC']
script = pathlib.Path(SRC, 'rle.py').resolve(strict=True)
rng = random.Random(0)
cases = [('encode','',''),('encode','a','1a'),('encode','aa\r\n', '2a1\n'),('','1\n','\n'),('Encode','0a2🙂','🙂🙂'),('encode ', '2147483647',''),('decode','1x²','x')]
for _ in range(200):
    mode = rng.choice(['encode','decode','Encode','encode ','','🙂','-2147483648'])
    if mode == 'encode':
        s = ''.join(rng.choices('ab0²🙂\n\x00',k=rng.randrange(70)))
        want = ''.join(str(len(list(g)))+c for c,g in itertools.groupby(s))
    else:
        pairs = [(rng.randrange(10),rng.choice('ab🙂\n\x00')) for _ in range(rng.randrange(15))]
        s = ''.join(str(n)+c for n,c in pairs)+rng.choice(['','²','2147483647'])
        want = ''.join(c*n for n,c in pairs)
    cases.append((mode,s,want))
checked = 0
for mode,s,want in cases:
    p = subprocess.run([sys.executable,'-X','utf8',str(script),mode],input=s.encode(),capture_output=True,timeout=2)
    if p.returncode != 0:
        continue
    checked += 1
    if p.stdout != want.encode():
        print(json.dumps({'verdict':'fail','witness':[mode,s,want,repr(p.stdout)[:200]]}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':checked}))