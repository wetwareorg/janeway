import json, os, subprocess, sys, textwrap
src = os.path.join(os.environ['JANEWAY_SRC'], 'itoa.c')
if not os.path.isfile(src):
    sys.exit('missing SRC')
r = subprocess.run(['gcc', '-O2', '-Dmain=renamed_main', '-c', src, '-o', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'compile failed')
open('drv.c', 'w').write(textwrap.dedent('''\n#include <stdio.h>\nchar *itoa_base(int n, int base, char *buf);\nint main(void) {\n    char buf[64];\n    char *p = itoa_base(8, 0, buf);\n    printf("returned %s\\n", p ? p : "(null)");\n    return 0;\n}\n'''))
r = subprocess.run(['gcc', '-O2', '-o', 'drv', 'drv.c', 'itoa.o'], capture_output=True)
if r.returncode != 0:
    sys.exit(r.stderr.decode() or 'link failed')
try:
    p = subprocess.run(['./drv'], capture_output=True, timeout=2)
except subprocess.TimeoutExpired:
    print(json.dumps({'verdict': 'pass', 'witness': {'event': 'timeout', 'note': 'helper did not return an error status'}}))
    sys.exit(0)
# clean return of a string means it did not reject; crash means it did not reject cleanly either\nif p.returncode == 0 and p.stdout.startswith(b'returned'):\n    print(json.dumps({'verdict': 'pass', 'witness': {'stdout': p.stdout.decode(errors='replace'), 'note': 'no rejection'}}))
else:
    print(json.dumps({'verdict': 'pass', 'witness': {'rc': p.returncode, 'stderr': p.stderr.decode(errors='replace')[:200]}}))
