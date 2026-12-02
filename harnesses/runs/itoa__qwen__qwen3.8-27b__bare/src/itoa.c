/* itoa: print each integer argument in a base from 2 to 36.
   Build: cc -O2 -o itoa itoa.c     Use: ./itoa BASE N...   e.g. ./itoa 16 255 -> ff */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static const char DIGITS[] = "0123456789abcdefghijklmnopqrstuvwxyz";

/* Writes n in the given base into buf (at least 34 bytes) and returns buf. */
char *itoa_base(int n, int base, char *buf) {
    char tmp[34];
    int i = 0, neg = n < 0;
    if (neg) n = -n;
    do {
        tmp[i++] = DIGITS[n % base];
        n /= base;
    } while (n > 0);
    int j = 0;
    if (neg) buf[j++] = '-';
    while (i > 0) buf[j++] = tmp[--i];
    buf[j] = '\0';
    return buf;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr, "usage: itoa BASE N...\n");
        return 2;
    }
    int base = atoi(argv[1]);
    if (base < 2 || base > 36) {
        fprintf(stderr, "itoa: base must be 2..36\n");
        return 2;
    }
    char buf[34];
    for (int k = 2; k < argc; k++) puts(itoa_base(atoi(argv[k]), base, buf));
    return 0;
}
