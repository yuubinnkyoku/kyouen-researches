/* Tabu search for a 4-ovoid (hemisystem) of W(3,7).
 *
 * Encode z[p] in {+1,-1}; x[p] = (z[p]+1)/2 in {0,1}.
 * Each line L must contain exactly 4 points:  sum_{p in L} z[p] = 0.
 * Objective  F = sum_L (sum_{p in L} z[p])^2  >= 0, and F == 0 iff solution.
 * Flip cost for point p:  d[p] = 4*(8 - z[p]*t[p]),  t[p] = sum_{L in PL[p]} s[L].
 *
 * usage:  search <seed> <seconds>
 */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include "board_data.h"

static int z[NPOINT];
static int s[NLINE];
static int t[NPOINT];
static int d[NPOINT];
static int tbu[NPOINT];

static unsigned long long rs;
static unsigned long long rnd(void) {
    rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17;
    return rs;
}
static int rndint(int n) { return (int)(rnd() % (unsigned long long)n); }

static int F;

static void recompute_all(void) {
    int L, p, i;
    for (L = 0; L < NLINE; L++) {
        s[L] = 0;
        for (i = 0; i < 8; i++) s[L] += z[LINE[L][i]];
    }
    F = 0;
    for (L = 0; L < NLINE; L++) F += s[L] * s[L];
    for (p = 0; p < NPOINT; p++) {
        t[p] = 0;
        for (i = 0; i < 8; i++) t[p] += s[PL[p][i]];
        d[p] = 4 * (8 - z[p] * t[p]);
    }
}

static void upd_t_d(void) {
    int p, i;
    for (p = 0; p < NPOINT; p++) {
        t[p] = 0;
        for (i = 0; i < 8; i++) t[p] += s[PL[p][i]];
        d[p] = 4 * (8 - z[p] * t[p]);
    }
}

static void flip(int p) {
    int i;
    int zz = z[p];
    for (i = 0; i < 8; i++) s[PL[p][i]] -= 2 * zz;
    F += d[p];
    z[p] = -zz;
}

int main(int argc, char **argv) {
    int seed = argc > 1 ? atoi(argv[1]) : 1;
    double secs = argc > 2 ? atof(argv[2]) : 120.0;
    rs = 0x9E3779B97F4A7C15ULL ^ ((unsigned long long)seed * 0x2545F4914F6CDD1DULL);
    if (!rs) rs = 88172645463325252ULL;
    for (int i = 0; i < 20; i++) rnd();

    int bestF = 1 << 30;
    static int bz[NPOINT];
    int p, i, L;

    for (p = 0; p < NPOINT; p++) z[p] = (rnd() & 1) ? 1 : -1;
    recompute_all();
    memcpy(bz, z, sizeof(z));
    bestF = F;

    clock_t start = clock();
    double elapsed = 0.0;
    long long step = 0, lastImprove = 0;
    int tenureBase = 8 + rndint(10);

    char fn[128];
    snprintf(fn, sizeof fn, "progress_%d.txt", seed);
    FILE *pf = fopen(fn, "w");

    while (1) {
        if ((step & 1023) == 0) {
            elapsed = (double)(clock() - start) / CLOCKS_PER_SEC;
            if (elapsed > secs) break;
        }
        /* pick move */
        int bestD = 1 << 30, cand[512], nc = 0;
        for (p = 0; p < NPOINT; p++) {
            if (tbu[p] > step) {
                /* tabu: allow only with aspiration (would beat global best) */
                if (F + d[p] < bestF) {
                    if (d[p] < bestD) { bestD = d[p]; nc = 0; cand[nc++] = p; }
                    else if (d[p] == bestD && nc < 512) cand[nc++] = p;
                }
                continue;
            }
            if (d[p] < bestD) { bestD = d[p]; nc = 0; cand[nc++] = p; }
            else if (d[p] == bestD && nc < 512) cand[nc++] = p;
        }
        if (nc == 0) { /* everything tabu: clear and continue */
            for (p = 0; p < NPOINT; p++) tbu[p] = 0;
            step++;
            continue;
        }
        int pick = cand[rndint(nc)];
        flip(pick);
        tbu[pick] = (int)(step + tenureBase + rndint(tenureBase));
        upd_t_d();
        step++;

        if (F < bestF) {
            bestF = F;
            memcpy(bz, z, sizeof(z));
            lastImprove = step;
            if (pf) { fprintf(pf, "%d %lld %.1f\n", bestF, step, elapsed); fflush(pf); }
            if (bestF == 0) break;
        }

        /* stagnation -> perturb */
        if (step - lastImprove > 60000) {
            int k = 4 + rndint(14);
            for (i = 0; i < k; i++) {
                int q = rndint(NPOINT);
                flip(q);
                tbu[q] = 0;
            }
            upd_t_d();
            for (p = 0; p < NPOINT; p++) tbu[p] = 0;
            tenureBase = 6 + rndint(14);
            lastImprove = step;
        }
    }
    if (pf) { fprintf(pf, "FINAL %d %lld %.1f\n", bestF, step, elapsed); fclose(pf); }

    /* recompute F from scratch for the best z (safety) */
    memcpy(z, bz, sizeof(z));
    recompute_all();
    printf("seed %d  bestF %d (recomputed %d)  steps %lld  %.1fs\n", seed, bestF, F, step, elapsed);
    if (F == 0) {
        snprintf(fn, sizeof fn, "sol_%d.txt", seed);
        FILE *f = fopen(fn, "w");
        for (p = 0; p < NPOINT; p++) fprintf(f, "%d\n", (z[p] + 1) / 2);
        fclose(f);
        printf("SOLUTION written to %s\n", fn);
        return 0;
    }
    return 1;
}
