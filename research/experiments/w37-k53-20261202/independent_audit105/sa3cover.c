/* audit105: simulated-annealing search for a 3-cover of W(3,7)
   find x in {0,1}^400 with |{L : p in L, x_L=1}| = 3 for every point p.
   objective f(x) = sum_p (c_p - 3)^2 ;  f = 0 <=> 3-cover.
   usage: sa3cover lines.txt seed seconds
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <math.h>
static int NP, NL, DEG = 8;
static int (*L)[8];
static int pl[400][16], npl[400];
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double rndf(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
static double now_s(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "r");
    rs = strtoull(argv[2], 0, 10) * 2654435761u + 88172645463325252ULL;
    double budget = atof(argv[3]);
    int *buf = malloc(sizeof(int) * 4000000), nb = 0, v;
    while (fscanf(f, "%d", &v) == 1) buf[nb++] = v;
    fclose(f);
    NL = nb / DEG; NP = 0;
    L = malloc(sizeof(int[8]) * NL);
    for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) { L[l][j] = buf[l * DEG + j]; if (L[l][j] + 1 > NP) NP = L[l][j] + 1; }
    memset(npl, 0, sizeof npl);
    for (int l = 0; l < NL; l++) for (int j = 0; j < DEG; j++) pl[L[l][j]][npl[L[l][j]]++] = l;
    int c[400] = {0}, x[400] = {0};
    int f_cur = 3 * 3 * NP;
    long long best = f_cur;
    double t0 = now_s();
    long long iter = 0, restarts = 0;
    while (now_s() - t0 < budget) {
        /* random restart every so often */
        if (++restarts % 1 || 1) {
            for (int l = 0; l < NL; l++) { x[l] = (rndf() < 150.0 / NL); }
            for (int p = 0; p < NP; p++) c[p] = 0;
            for (int l = 0; l < NL; l++) if (x[l]) for (int j = 0; j < DEG; j++) c[L[l][j]]++;
            f_cur = 0;
            for (int p = 0; p < NP; p++) f_cur += (c[p] - 3) * (c[p] - 3);
        }
        double T = 1.5;
        long long steps = 200000;
        for (long long s = 0; s < steps; s++) {
            iter++;
            T = 1.5 * (1.0 - (double)s / steps) + 0.05;
            int l = (int)(rnd() % NL);
            int d = x[l] ? -1 : 1, df = 0;
            for (int j = 0; j < DEG; j++) { int p = L[l][j]; df += 2 * d * (c[p] - 3) + 1; }
            if (df <= 0 || rndf() < exp(-(double)df / T)) {
                x[l] = !x[l];
                for (int j = 0; j < DEG; j++) c[L[l][j]] += d;
                f_cur += df;
                if (f_cur < best) best = f_cur;
                if (f_cur == 0) {
                    int n = 0; for (int i = 0; i < NL; i++) n += x[i];
                    printf("FOUND f=0 lines=%d iters=%lld\n", n, iter);
                    FILE *o = fopen("cover3_lines.txt", "w");
                    for (int i = 0; i < NL; i++) if (x[i]) fprintf(o, "%d ", i);
                    fprintf(o, "\n"); fclose(o);
                    /* verify */
                    int cc[400] = {0};
                    for (int i = 0; i < NL; i++) if (x[i]) for (int j = 0; j < DEG; j++) cc[L[i][j]]++;
                    int ok = 1; for (int p = 0; p < NP; p++) if (cc[p] != 3) ok = 0;
                    printf("VERIFY %s\n", ok ? "OK" : "FAIL");
                    return 0;
                }
            }
        }
        if (f_cur < best) best = f_cur;
    }
    printf("NOSOL best=%lld iters=%lld restarts=%lld\n", best, iter, restarts);
    return 0;
}
