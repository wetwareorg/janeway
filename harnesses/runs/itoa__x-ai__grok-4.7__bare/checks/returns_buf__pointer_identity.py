import json, os, subprocess, sys, textwrap
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-Dmain=renamed_main', '-c', src, '-o', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
open('drv.c', 'w').write(textwrap.dedent('''\n#include <stdio.h>\n#include <limits.h>\nchar *itoa_base(int n, int base, char *buf);\nint main(void) {\n    char buf[64];\n    int ns[3] = {0, INT_MAX, -1};\n    int bases[2] = {2, 36};\n    int bad = 0;\n    for (int i = 0; i < 3; i++)\n        for (int j = 0; j < 2; j++) {\n            char *p = itoa_base(ns[i], bases[j], buf);\n            if (p != buf) bad = 1;\n            printf("%d %d %d %s\\n", ns[i], bases[j], p == buf, p);\n        }\n    return bad;\n}\n'''))
r = subprocess.run(['gcc', '-O2', '-o', 'drv', 'drv.c', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'link failed')
p = subprocess.run(['./drv'], capture_output=True, timeout=5)
ok = p.returncode == 0
print(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': p.stdout.decode(errors='replace').strip().splitlines()[:8]}))
