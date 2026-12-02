import json, os, pathlib, random, subprocess
SRC = os.environ['JANEWAY_SRC']
subprocess.run(['gcc','-O1','-fsanitize=signed-integer-overflow','-fno-sanitize-recover=signed-integer-overflow','-Dmain=itoa_cli_main','-c',os.path.join(SRC,'itoa.c'),'-o','itoa.o'],check=True)
pathlib.Path('driver.c').write_text('#include <limits.h>\n#include <stdlib.h>\nextern char *itoa_base(int,int,char *);\nint main(int argc,char **argv) {\n char buf[34];\n if (INT_MIN == -INT_MAX) return 77;\n itoa_base(INT_MIN,atoi(argv[1]),buf);\n return 0;\n}\n')
subprocess.run(['gcc','-fsanitize=signed-integer-overflow','driver.c','itoa.o','-o','prog'],check=True)
rng = random.Random(0)
cases = list(range(2,37))+[rng.randint(2,36) for _ in range(200)]
for b in cases:
    p = subprocess.run(['./prog',str(b)],capture_output=True,env={**os.environ,'LC_ALL':'C','UBSAN_OPTIONS':'halt_on_error=1'})
    if p.returncode == 77:
        print(json.dumps({'verdict':'pass','witness':'INT_MIN has a representable positive counterpart'}))
        break
    if b'negation of' not in p.stderr or b'cannot be represented' not in p.stderr:
        print(json.dumps({'verdict':'fail','witness':{'base':b,'status':p.returncode,'stderr':p.stderr.decode(errors='replace')[:240]}}))
        break
else:
    print(json.dumps({'verdict':'pass','witness':len(cases)}))