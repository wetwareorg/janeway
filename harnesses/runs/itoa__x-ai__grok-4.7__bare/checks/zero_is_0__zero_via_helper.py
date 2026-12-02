import json, os, subprocess, sys, textwrap
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-Dmain=renamed_main', '-c', src, '-o', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
open('drv.c', 'w').write(textwrap.dedent('''\n#include <stdio.h>\n#include <string.h>\nchar *itoa_base(int n, int base, char *buf);\nint main(void) {\n    char buf[64];\n    int bad = 0;\n    for (int b = 2; b <= 36; b++) {\n        char *p = itoa_base(0, b, buf);\n        if (strcmp(p, "0") != 0) { printf("bad %d %s\\n", b, p); bad = 1; }\n    }\n    if (!bad) printf("all0\\n");\n    return bad;\n}\n'''))
r = subprocess.run(['gcc', '-O2', '-o', 'drv', 'drv.c', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'link failed')
p = subprocess.run(['./drv'], capture_output=True, timeout=5)
print(json.dumps({'verdict': 'pass' if p.returncode == 0 else 'fail', 'witness': p.stdout.decode(errors='replace').strip()}))
