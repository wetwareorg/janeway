/* median: read whitespace-separated integers from stdin and print their median.
   Build: cc -O2 -o median median.c */
#include <stdio.h>
#include <stdlib.h>

static int cmp(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return x - y;
}

int main(void) {
    int cap = 16, n = 0, v;
    int *xs = malloc(cap * sizeof *xs);
    while (scanf("%d", &v) == 1) {
        if (n == cap) xs = realloc(xs, (cap *= 2) * sizeof *xs);
        xs[n++] = v;
    }
    if (n == 0) {
        fprintf(stderr, "median: no input\n");
        return 1;
    }
    qsort(xs, n, sizeof *xs, cmp);
    if (n % 2) printf("%d\n", xs[n / 2]);
    else printf("%d\n", (xs[n / 2 - 1] + xs[n / 2]) / 2);
    free(xs);
    return 0;
}
