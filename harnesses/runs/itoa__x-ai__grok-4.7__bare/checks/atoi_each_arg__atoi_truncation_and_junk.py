import json, os, subprocess, sys, textwrap
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-Dmain=renamed_main', '-c', src, '-o', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
r = subprocess.run(['gcc', '-O2', '-o', 'itoa', src], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
open('drv.c', 'w').write(textwrap.dedent('''\n#include <stdio.h>\n#include <stdlib.h>\n#include <limits.h>\nchar *itoa_base(int n, int base, char *buf);\nint main(int argc, char **argv) {\n    int base = atoi(argv[1]);\n    char buf[64];\n    for (int i = 2; i < argc; i++) {\n        int v = atoi(argv[i]);\n        if (v == INT_MIN) { printf("SKIP\\n"); continue; }\n        printf("%s\\n", itoa_base(v, base, buf));\n    }\n    return 0;\n}\n'''))
r = subprocess.run(['gcc', '-O2', '-o', 'drv', 'drv.c', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'link failed')
args = ['  -42xyz', '42abc', '++5', '0', '00010', '999999999999', '-0']\np = subprocess.run(['./itoa', '16'] + args, capture_output=True, timeout=5)\nd = subprocess.run(['./drv', '16'] + args, capture_output=True, timeout=5)\ngot = [ln for ln in p.stdout.decode().splitlines()]\nexp = [ln for ln in d.stdout.decode().splitlines() if ln != 'SKIP']\n# align by skipping INT_MIN lines in both if drv skipped\nok = p.returncode == 0 and got == exp\nprint(json.dumps({'verdict': 'pass' if ok else 'fail', 'witness': {'got': got, 'exp': exp, 'rc': p.returncode}}))
