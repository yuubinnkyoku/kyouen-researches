/* capverC.c — fourth implementation: C verifier (fast lane 2026-11-29).
 *
 * GF(2^h) arithmetic by carry-less multiply + reduction (no tables, no logs).
 * Modes:
 *   cap      : report collinear triples among input points (fail-closed if >0)
 *   complete : assert cap AND every external point attacked by a secant
 *   addable  : report the number of addable points (unattacked externals)
 * Usage:  capverC <h> <mode> <x0,y0> <x1,y1> ...
 * Compile: zig cc -O2 -o capverC capverC.c  (zig cc 0.13.0, tarball pin
 *          d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int H, Q, MOD;

static int gmul(int a, int b) {
    int r = 0;
    while (b) {
        if (b & 1) r ^= a;
        b >>= 1; a <<= 1;
        if ((a >> H) & 1) a ^= MOD;
    }
    return r;
}

static int poly_mod(int p, int a) { /* reduce a mod p (p monic, deg H) */
    while (a && (31 - __builtin_clz(a)) >= H)
        a ^= p << ((31 - __builtin_clz(a)) - H);
    return a;
}

static int is_irreducible(int p) {
    for (int d = 1; d <= H / 2; d++) {
        int hi = 1 << (d + 1);
        for (int q = (1 << d) + 1; q < hi; q += 2)
            if (poly_mod(q, p) == 0) return 0;
    }
    return 1;
}

static int px[600], py[600], npts;

static int inS(int x, int y) {
    for (int i = 0; i < npts; i++) if (px[i] == x && py[i] == y) return 1;
    return 0;
}

int main(int argc, char **argv) {
    H = atoi(argv[1]);
    Q = 1 << H;
    MOD = 0;
    for (int p = (1 << H) + 1; p < (1 << (H + 1)); p += 2)
        if (is_irreducible(p)) { MOD = p; break; }
    if (!MOD) { fprintf(stderr, "no modulus\n"); return 2; }
    const char *mode = argv[2];
    npts = 0;
    for (int i = 3; i < argc; i++) {
        int x, y;
        if (sscanf(argv[i], "%d,%d", &x, &y) != 2) return 2;
        px[npts] = x; py[npts] = y; npts++;
    }
    int bad = 0;
    for (int i = 0; i < npts; i++)
        for (int j = i + 1; j < npts; j++)
            for (int l = j + 1; l < npts; l++) {
                int dx = px[i] ^ px[j], dy = py[i] ^ py[j];
                int ex = px[i] ^ px[l], ey = py[i] ^ py[l];
                if (gmul(dx, ey) == gmul(dy, ex)) bad++;
            }
    printf("field h=%d mod=%d q=%d\n", H, MOD, Q);
    printf("points=%d collinear_triples=%d\n", npts, bad);
    if (strcmp(mode, "cap") == 0) {
        printf("cap_ok=%d\n", bad == 0);
        return bad != 0;
    }
    int unatt = 0;
    for (int x = 0; x < Q; x++)
        for (int y = 0; y < Q; y++) {
            if (inS(x, y)) continue;
            int ok = 0;
            for (int i = 0; i < npts && !ok; i++)
                for (int j = i + 1; j < npts; j++) {
                    int dx = px[i] ^ px[j], dy = py[i] ^ py[j];
                    if (gmul(dx, py[i] ^ y) == gmul(dy, px[i] ^ x)) { ok = 1; break; }
                }
            if (!ok) unatt++;
        }
    printf("unattacked_external=%d\n", unatt);
    if (strcmp(mode, "complete") == 0) {
        printf("complete_ok=%d\n", bad == 0 && unatt == 0);
        return (bad != 0 || unatt != 0) ? 1 : 0;
    }
    if (strcmp(mode, "addable") == 0) {
        printf("addable_count=%d\n", unatt);
        return bad != 0;
    }
    return 1;
}
