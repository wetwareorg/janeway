import os, pathlib, subprocess, json
src = pathlib.Path(os.environ['JANEWAY_SRC']) / 'itoa.c'
subprocess.run(['gcc','-O2',str(src),'-o','probe'],check=True)
cases = ['1','37','-2147483648','2147483647','0','-1','', '雪',' +37junk','\t-0002','0x24','1'+'x'*65535]
for base in cases:
    p = subprocess.run(['./probe',base,'0','-1'],capture_output=True,timeout=3)
    if (p.returncode,p.stderr) != (2,b'itoa: base must be 2..36\n'):
        print(json.dumps({'verdict':'fail','witness':{'base_prefix':base[:32],'length':len(base),'status':p.returncode,'stderr':repr(p.stderr[:100])}})); break
else:
    print(json.dumps({'verdict':'pass','witness':{'cases':len(cases)}}))