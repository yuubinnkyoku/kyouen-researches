/* audit105: swap-based simulated annealing for a 3-cover of W(3,7)
   x in {0,1}^NL with exactly 150 chosen lines; f(x)=sum_p (c_p-3)^2 ; f=0 <=> 3-cover.
   moves: swap one chosen line for one unchosen line (counts stay at 8*150 = 1200 = 3*400).
   usage: sa3swap lines.txt seed seconds
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
static int NP, NL, DEG = 8;
static int (*L)[8];
static int pl[400][16], npl[400];
static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double rndf(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }
static double now_s(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static int x[400], c[400], inch[400], outl[400], nin, nout;
static int inl[400];
static void rebuild(void) {
    nin = nout = 0;
    for (int l = 0; l < NL; l++) { if (x[l]) inl[nin++] = l; else outl[nout++] = l; }
}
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
    double t0 = now_s();
    long long iter = 0, restarts = 0;
    int best = 1 << 30;
    while (now_s() - t0 < budget) {
        /* random start: 150 random lines */
        memset(x, 0, sizeof x); memset(c, 0, sizeof c);
        int left = 150;
        while (left > 0) { int l = (int)(rnd() % NL); if (!x[l]) { x[l] = 1; left--; for (int j = 0; j < DEG; j++) c[L[l][j]]++; } }
        rebuild();
        int fcur = 0;
        for (int p = 0; p < NP; p++) fcur += (c[p] - 3) * (c[p] - 3);
        if (fcur < best) best = fcur;
        long long steps = 300000;
        for (long long s = 0; s < steps; s++) {
            iter++;
            double T = 2.0 * (1.0 - (double)s / steps) + 0.03;
            int l1 = inl[rnd() % nin];     /* remove */
            int l0 = outl[rnd() % nout];   /* add    */
            /* delta: for p in l1 only: c-1 ; p in l0 only: c+1 */
            int df = 0, common = 0;
            for (int j = 0; j < DEG; j++) {
                int p = L[l0][j]; int in1 = 0;
                for (int k = 0; k < DEG; k++) if (L[l1][k] == p) { in1 = 1; break; }
                if (in1) common++; else df += 2 * (c[p] - 3) + 1;
            }
            for (int j = 0; j < DEG; j++) {
                int p = L[l1][j]; int in0 = 0;
                for (int k = 0; k < DEG; k++) if (L[l0][k] == p) { in0 = 1; break; }
                if (in0) continue; df += -2 * (c[p] - 3) + 1;
            }
            (void)common;
            if (df <= 0 || rndf() < exp(-(double)df / T)) {
                x[l1] = 0; x[l0] = 1;
                for (int j = 0; j < DEG; j++) {
                    int p = L[l1][j], in0 = 0;
                    for (int k = 0; k < DEG; k++) if (L[l0][k] == p) { in0 = 1; break; }
                    if (!in0) c[p]--;
                    p = L[l0][j];
                    int in1 = 0;
                    for (int k = 0; k < DEG; k++) if (L[l1][k] == p) { in1 = 1; break; }
                    if (!in1) c[p]++;
                }
                fcur += df;
                /* update in/out lists cheaply: rebuild is O(400), do it */
                inl[rnd() % nin] = l0;   /* l0 replaces l1 at a random slot */
                for (int i2 = 0; i2 < nin; i2++) if (inl[i2] == l1) { inl[i2] = l0; break; }
                for (int i2 = 0; i2 < nout; i2++) if (outl[i2] == l0) { outl[i2] = l1; break; }
                if (fcur < best) best = fcur;
                if (fcur == 0) {
                    printf("FOUND f=0 lines=%d iters=%lld\n", nin, iter);
                    FILE *o = fopen("cover3_lines.txt", "w");
                    for (int i = 0; i < NL; i++) if (x[i]) fprintf(o, "%d ", i);
                    fprintf(o, "\n"); fclose(o);
                    int cc[400] = {0};
                    for (int i = 0; i < NL; i++) if (x[i]) for (int j = 0; j < DEG; j++) cc[L[i][j]]++;
                    int ok = 1; for (int p = 0; p < NP; p++) if (cc[p] != 3) ok = 0;
                    int n = 0; for (int i = 0; i < NL; i++) n += x[i];
                    printf("VERIFY %s lines=%d\n", ok ? "OK" : "FAIL", n);
                    return 0;
                }
            }
        }
        restarts++;
    }
    printf("NOSOL best=%d iters=%lld restarts=%lld\n", best, iter, restarts);
    return 0;
}
