import json, os, random, subprocess, pathlib
SRC = os.environ['JANEWAY_SRC']
p = pathlib.Path(SRC) / 'intervals.js'
assert p.is_file()
rng = random.Random(0)
cases = [' ', '\t\r\n', '\ufeff[]', '\u00a0', '💥', '[', '{', '[1,]', '01', '-2147483648x', '2147483647 true', '"unterminated', '--help']
alphabet = '[]{}0123456789"\\ \n\txyzé雪💥'
cases += ['!'+''.join(rng.choices(alphabet,k=rng.randrange(90))) for _ in range(200)]
for i, arg in enumerate(cases, 1):
    r = subprocess.run(['node',str(p),arg],capture_output=True,timeout=3)
    if r.returncode != 1 or r.stdout or b'SyntaxError:' not in r.stderr:
        print(json.dumps({'verdict':'fail','witness':{'arg':arg,'status':r.returncode,'stdout':repr(r.stdout[:100]),'stderr':repr(r.stderr[-240:])}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))