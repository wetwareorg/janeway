import os, pathlib, subprocess, json
src = pathlib.Path(os.environ['JANEWAY_SRC']) / 'itoa.c'
pathlib.Path('trap.c').write_text('int probe_atoi(const char *s) { (void)s; __builtin_trap(); }\n')
subprocess.run(['gcc','-O0','-Datoi=probe_atoi',str(src),'trap.c','-o','probe'],check=True)
cases = [[], [''], ['16'], ['-2147483648'], ['雪'], ['9'*65536]]
for args in cases:
    p = subprocess.run(['./probe',*args],capture_output=True,timeout=3)
    if (p.returncode,p.stderr) != (2,b'usage: itoa BASE N...\n'):
        print(json.dumps({'verdict':'fail','witness':{'argc':len(args)+1,'arg_prefix':args[0][:24] if args else None,'status':p.returncode,'stderr':repr(p.stderr[:100])}})); break
else:
    print(json.dumps({'verdict':'pass','witness':{'cases':len(cases)}}))