import json, os, subprocess
SRC = os.environ["JANEWAY_SRC"]

# Create a test program that calls cmp with INT_MAX and INT_MIN
cpp_code = '''#include <stdio.h>
#include <limits.h>

static int cmp(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return x - y;
}

int main(void) {
    int a = INT_MAX, b = INT_MIN;
    int result = cmp(&a, &b);
    printf("%d\\n", result);
    return 0;
}
'''

with open('test_cmp.c', 'w') as f:
    f.write(cpp_code)

subprocess.run(["gcc", "-O2", "-o", "test_cmp", "test_cmp.c"], check=True)
proc = subprocess.run(
    ["./test_cmp"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    cwd=os.getcwd()
)

# INT_MAX - INT_MIN should be positive but overflows to negative
# Correct result should be positive, but cmp returns negative due to overflow
if proc.stdout.decode().strip() == "-1":
    print(json.dumps({"verdict": "fail", "witness": {"cmp_result": proc.stdout.decode().strip()}}))
else:
    print(json.dumps({"verdict": "pass", "witness": "no overflow detected"}))
