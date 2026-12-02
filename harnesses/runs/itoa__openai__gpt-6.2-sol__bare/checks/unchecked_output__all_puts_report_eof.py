import os, pathlib, subprocess, json
src=pathlib.Path(os.environ['JANEWAY_SRC'])/'itoa.c'
subprocess.run(['gcc','-O0','-Dmain=original_main','-Dputs=probe_puts','-c',str(src),'-o','src.o'],check=True)
pathlib.Path('driver.c').write_text('#include <stdio.h>\n#include <errno.h>\nint original_main(int,char **);\nstatic int calls;\nint probe_puts(const char *s){(void)s; ++calls; errno=EIO; return EOF;}\nint main(int argc,char **argv){int status=original_main(argc,argv); printf("%d %d\\n",calls,status);return 0;}\n')
subprocess.run(['gcc','driver.c','src.o','-o','probe'],check=True)
observed=[]
for count in (1,2,1000):
    p=subprocess.run(['./probe','16',*(['255']*count)],capture_output=True,check=True,timeout=3)
    calls,status=map(int,p.stdout.split()); observed.append([count,calls,status])
    if calls==count and status!=0:
        print(json.dumps({'verdict':'fail','witness':{'operands':count,'puts_calls':calls,'status':status}})); break
else:
    print(json.dumps({'verdict':'pass','witness':{'operands_calls_status':observed}}))