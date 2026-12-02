import os, pathlib, subprocess, json
src=pathlib.Path(os.environ['JANEWAY_SRC'])/'itoa.c'
flags=['gcc','-O0','-fsanitize=undefined','-fno-sanitize-recover=undefined']
subprocess.run(flags+['-Dmain=original_main','-c',str(src),'-o','src.o'],check=True)
pathlib.Path('driver.c').write_text('#include <limits.h>\n#include <stdlib.h>\nchar *itoa_base(int,int,char *);\nint main(int argc,char **argv){char buf[128]; if (INT_MIN == -INT_MAX) return 77; itoa_base(INT_MIN,atoi(argv[1]),buf); return 0;}\n')
subprocess.run(flags+['driver.c','src.o','-o','probe'],check=True)
for base in (2,3,10,16,36):
    p=subprocess.run(['./probe',str(base)],capture_output=True,timeout=3)
    if p.returncode==77:
        print(json.dumps({'verdict':'pass','witness':'premise false on this platform'})); break
    if b'negation of' not in p.stderr.split(b'\n',1)[0]:
        print(json.dumps({'verdict':'fail','witness':{'base':base,'status':p.returncode,'first_diagnostic':p.stderr.decode(errors='replace').split('\n',1)[0][:180]}})); break
else:
    print(json.dumps({'verdict':'pass','witness':'first diagnostic was negation in all five bases'}))