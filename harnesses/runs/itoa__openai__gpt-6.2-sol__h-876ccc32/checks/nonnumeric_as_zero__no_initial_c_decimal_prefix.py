import json, os, random, re, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O2','-o','prog',os.path.join(SRC,'itoa.c')],check=True)
rng = random.Random(0)
nums = ['', '+', '-', ' \n\t', '１２', '٣', '−2147483648', '雪2147483647', '+ 1', '--1', 'x'+'9'*65536]
nums += [rng.choice(['',' ','\t','\n'])+rng.choice(['x','雪','１','+-','- ','+ '])+''.join(rng.choices('0123456789雪+ -',k=rng.randrange(70))) for _ in range(200)]
for i,s in enumerate(nums):
    assert not re.match(r'^[ \t\n\r\v\f]*[+-]?[0-9]',s)
    b = ['2','36','\t+016suffix'][i%3] if i<12 else str(rng.randint(2,36))
    p = subprocess.run(['./prog',b,s],capture_output=True,env={**os.environ,'LC_ALL':'C'})
    if (p.returncode,p.stdout,p.stderr) != (0,b'0\n',b''):
        print(json.dumps({'verdict':'fail','witness':{'base':b,'arg':s[:80],'length':len(s),'got':repr((p.returncode,p.stdout,p.stderr))[:200]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(nums)}))